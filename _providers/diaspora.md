---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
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
    pagination_ratio: na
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Aspects API from Diaspora — 2 operation(s) for aspects.
  name: Diaspora Aspects API
  phrasing_intents:
  - id: getAspects
    intent: List my contact aspects
    question: Which contact aspects have I created?
  - id: createAspects
    intent: Create a contact aspect
    question: How do I create a new contact group?
  - id: getAspectsByAspectId
    intent: Get a contact aspect
    question: What is the name of one aspect?
  - id: updateAspectsByAspectId
    intent: Rename or reorder a contact aspect
    question: Can I rename a contact aspect?
  - id: deleteAspectsByAspectId
    intent: Delete a contact aspect
    question: How do I remove a contact group?
  phrasing_ops: 5
  slug: diaspora-aspects-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Comments API from Diaspora — 3 operation(s) for comments.
  name: Diaspora Comments API
  phrasing_intents:
  - id: getPostsByPostGuidComments
    intent: List comments on a post
    question: What comments have been left on a post?
  - id: createPostsByPostGuidComments
    intent: Comment on a post
    question: How do I reply to a post?
  - id: deletePostsByPostGuidCommentsByCommentGuid
    intent: Delete a comment
    question: Can I delete a comment I posted?
  - id: createPostsByPostGuidCommentsByCommentGuidReport
    intent: Report a comment
    question: How do I flag a comment as inappropriate?
  phrasing_ops: 4
  slug: diaspora-comments-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Contacts API from Diaspora — 2 operation(s) for contacts.
  name: Diaspora Contacts API
  phrasing_intents:
  - id: getAspectsByAspectIdContacts
    intent: List contacts in an aspect
    question: Who are the people in one of my aspects?
  - id: createAspectsByAspectIdContacts
    intent: Add a contact to an aspect
    question: How do I put a person into an aspect?
  - id: deleteAspectsByAspectIdContactsByPersonGuid
    intent: Remove a contact from an aspect
    question: How do I take someone out of an aspect?
  phrasing_ops: 3
  slug: diaspora-contacts-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Conversations API from Diaspora — 3 operation(s) for conversations.
  name: Diaspora Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List all conversations
    question: Which conversations do I have in diaspora*?
  - id: createConversations
    intent: Start a new conversation
    question: How do I start a new conversation with someone?
  - id: getConversationsByConversationGuid
    intent: Get a conversation
    question: What are the details of one conversation?
  - id: deleteConversationsByConversationGuid
    intent: Hide a conversation
    question: How do I hide a conversation I don't want to see?
  - id: updateConversationsByConversationGuid
    intent: Mark a conversation as read
    question: How do I mark a conversation as read?
  - id: getConversationsByConversationGuidMessages
    intent: List messages in a conversation
    question: What messages are in a conversation?
  - id: createConversationsByConversationGuidMessages
    intent: Send a message to a conversation
    question: How do I reply to a conversation?
  phrasing_ops: 7
  slug: diaspora-conversations-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Likes API from Diaspora — 2 operation(s) for likes.
  name: Diaspora Likes API
  phrasing_intents:
  - id: getPostsByPostGuidCommentsByCommentGuidLikes
    intent: List likes on a comment
    question: Who has liked a particular comment on a post?
  - id: createPostsByPostGuidCommentsByCommentGuidLikes
    intent: Like a comment
    question: How do I like a comment on a post?
  - id: deletePostsByPostGuidCommentsByCommentGuidLikes
    intent: Unlike a comment
    question: How do I take back a like on a comment?
  - id: getPostsByPostGuidLikes
    intent: List likes on a post
    question: Who has liked a post?
  - id: createPostsByPostGuidLikes
    intent: Like a post
    question: How do I like a post?
  - id: deletePostsByPostGuidLikes
    intent: Unlike a post
    question: How do I take back a like on a post?
  phrasing_ops: 6
  slug: diaspora-likes-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Notifications API from Diaspora — 2 operation(s) for notifications.
  name: Diaspora Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List all notifications
    question: What notifications have I received?
  - id: getNotificationsByNotificationId
    intent: Get one notification
    question: How do I read a single notification?
  - id: updateNotificationsByNotificationId
    intent: Mark a notification as unread
    question: How do I mark a notification as unread?
  phrasing_ops: 3
  slug: diaspora-notifications-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Photos API from Diaspora — 2 operation(s) for photos.
  name: Diaspora Photos API
  phrasing_intents:
  - id: getPhotos
    intent: List my uploaded photos
    question: Which photos have I uploaded to diaspora*?
  - id: createPhotos
    intent: Upload a photo
    question: How do I upload a photo to diaspora*?
  - id: getPhotosByPhotoGuid
    intent: Get one photo
    question: How do I view a single photo by its GUID?
  - id: deletePhotosByPhotoGuid
    intent: Delete a photo
    question: How do I delete a photo I uploaded?
  phrasing_ops: 4
  slug: diaspora-photos-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Post interactions API from Diaspora — 5 operation(s) for post interactions.
  name: Diaspora Post interactions API
  phrasing_intents:
  - id: createPostsByPostGuidHide
    intent: Hide or unhide a post
    question: How do I hide a post from my stream?
  - id: createPostsByPostGuidMute
    intent: Mute a post
    question: How do I stop seeing a post in my stream?
  - id: createPostsByPostGuidReport
    intent: Report a post
    question: How do I report a post as inappropriate?
  - id: createPostsByPostGuidSubscribe
    intent: Subscribe to a post
    question: How do I follow a post so I see its replies?
  - id: createPostsByPostGuidVote
    intent: Vote on a poll
    question: How do I vote in a poll on a post?
  phrasing_ops: 5
  slug: diaspora-post-interactions-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Posts API from Diaspora — 2 operation(s) for posts.
  name: Diaspora Posts API
  phrasing_intents:
  - id: createPosts
    intent: Publish a post
    question: How do I post a status update on diaspora*?
  - id: getPostsByPostGuid
    intent: Get a post
    question: How do I read the text and author of a post?
  - id: deletePostsByPostGuid
    intent: Delete a post
    question: How do I delete a post I posted?
  phrasing_ops: 3
  slug: diaspora-posts-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Reshares API from Diaspora — 1 operation(s) for reshares.
  name: Diaspora Reshares API
  phrasing_intents:
  - id: getPostsByPostGuidReshares
    intent: List who reshared a post
    question: Who has reshared a particular post?
  - id: createPostsByPostGuidReshares
    intent: Reshare a post
    question: How do I reshare a post on diaspora*?
  phrasing_ops: 2
  slug: diaspora-reshares-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Search API from Diaspora — 3 operation(s) for search.
  name: Diaspora Search API
  phrasing_intents:
  - id: getSearchPosts
    intent: Search public posts
    question: Which public posts exist on diaspora?
  - id: getSearchTags
    intent: Search public tags
    question: What public hashtags exist on diaspora?
  - id: getSearchUsers
    intent: Search public users
    question: Who are the public users on diaspora?
  phrasing_ops: 3
  slug: diaspora-search-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Streams API from Diaspora — 7 operation(s) for streams.
  name: Diaspora Streams API
  phrasing_intents:
  - id: getStreamsActivity
    intent: Get the activity stream
    question: What is happening on my diaspora* pod right now?
  - id: getStreamsAspects
    intent: Get an aspect stream
    question: How do I see posts from one of my aspects?
  - id: getStreamsCommented
    intent: Get the commented stream
    question: Which posts have I commented on?
  - id: getStreamsLiked
    intent: Get the liked stream
    question: Which posts have I liked?
  - id: getStreamsMain
    intent: Get the main stream
    question: What does my main stream show?
  - id: getStreamsMentions
    intent: Get the mentions stream
    question: Who has mentioned me?
  - id: getStreamsTags
    intent: Get the tag stream
    question: Can I see posts tagged with a specific hashtag?
  phrasing_ops: 7
  slug: diaspora-streams-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Tag followings API from Diaspora — 2 operation(s) for tag followings.
  name: Diaspora Tag followings API
  phrasing_intents:
  - id: getTagFollowings
    intent: List followed tags
    question: Which hashtags am I following on diaspora*?
  - id: createTagFollowings
    intent: Follow a tag
    question: How do I follow a hashtag on diaspora*?
  - id: deleteTagFollowingsByTagName
    intent: Unfollow a tag
    question: How do I stop following a hashtag?
  phrasing_ops: 3
  slug: diaspora-tag-followings-api
- baseURL: https://diaspora.social/api/v1
  baseurl_source: declared
  description: The Users API from Diaspora — 5 operation(s) for users.
  name: Diaspora Users API
  phrasing_intents:
  - id: getUser
    intent: Get my own profile
    question: What name, location and bio do I have on diaspora*?
  - id: updateUser
    intent: Update my profile
    question: How do I change my profile name or bio?
  - id: getUsersByPersonGuid
    intent: Get another user's profile
    question: What does a particular person's profile say about them?
  - id: createUsersByPersonGuidBlock
    intent: Block a user
    question: How do I block someone on diaspora*?
  - id: deleteUsersByPersonGuidBlock
    intent: Unblock a user
    question: How do I unblock someone I blocked?
  - id: getUsersByPersonGuidPhotos
    intent: List a user's photos
    question: What photos has a person posted?
  - id: getUsersByPersonGuidPosts
    intent: List a user's posts
    question: What has a person posted on diaspora*?
  phrasing_ops: 7
  slug: diaspora-users-api
artifact_total: 38
collections:
- collection_type: open
  name: diaspora* Aspects API
  slug: open-diaspora-aspects-api
- collection_type: open
  name: diaspora* Aspects Comments API
  slug: open-diaspora-comments-api
- collection_type: open
  name: diaspora* Aspects Contacts API
  slug: open-diaspora-contacts-api
- collection_type: open
  name: diaspora* Aspects Conversations API
  slug: open-diaspora-conversations-api
- collection_type: open
  name: diaspora* Aspects Likes API
  slug: open-diaspora-likes-api
- collection_type: open
  name: diaspora* Aspects Notifications API
  slug: open-diaspora-notifications-api
- collection_type: open
  name: diaspora* Aspects Photos API
  slug: open-diaspora-photos-api
- collection_type: open
  name: diaspora* Aspects Post interactions API
  slug: open-diaspora-post-interactions-api
- collection_type: open
  name: diaspora* Aspects Posts API
  slug: open-diaspora-posts-api
- collection_type: open
  name: diaspora* Aspects Reshares API
  slug: open-diaspora-reshares-api
- collection_type: open
  name: diaspora* Aspects Search API
  slug: open-diaspora-search-api
- collection_type: open
  name: diaspora* Aspects Streams API
  slug: open-diaspora-streams-api
- collection_type: open
  name: diaspora* Aspects Tag followings API
  slug: open-diaspora-tag-followings-api
- collection_type: open
  name: diaspora* Aspects Users API
  slug: open-diaspora-users-api
common:
- group: auth
  href: https://artifacts.apis.io/diaspora/security/diaspora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diaspora-domain-security.yml
- group: other
  href: https://artifacts.apis.io/diaspora/capabilities/diaspora-capability-edges.yml
  title: Diaspora Business Capability Map
  type: CapabilityMap
  url: capabilities/diaspora-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/diaspora/api-documentation/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/diaspora/api-documentation/blob/master/CONTRIBUTING.md
- group: commercial
  title: CC-BY-SA-4.0
  type: License
  url: https://github.com/diaspora/api-documentation/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://diasporafoundation.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://diaspora.github.io/api-documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://diaspora.github.io/api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://diaspora.github.io/api-documentation/
- group: other
  title: ''
  type: Wiki
  url: https://wiki.diasporafoundation.org/Main_Page
- group: start
  title: ''
  type: GettingStarted
  url: https://diasporafoundation.org/tutorials
- group: operate
  title: ''
  type: Support
  url: https://discourse.diasporafoundation.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.diasporafoundation.org/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.diasporafoundation.org/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/diaspora
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/diaspora/diaspora/issues
- group: start
  title: ''
  type: SignUp
  url: https://diasporafoundation.org/getting_started/sign_up
- group: other
  title: ''
  type: GetInvolved
  url: https://diasporafoundation.org/get_involved
- group: operate
  title: ''
  type: ChangeLog
  url: https://raw.githubusercontent.com/diaspora/diaspora/develop/Changelog.md
- group: build
  href: https://artifacts.apis.io/diaspora/packages/diaspora-packages.yml
  title: ''
  type: Packages
  url: packages/diaspora-packages.yml
- group: agent
  href: https://artifacts.apis.io/diaspora/well-known/diaspora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diaspora-well-known.yml
- group: agent
  href: https://artifacts.apis.io/diaspora/mcp/diaspora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/diaspora-mcp.yml
- group: agent
  href: https://artifacts.apis.io/diaspora/llms/diaspora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diaspora-llms.txt
- group: other
  href: https://artifacts.apis.io/diaspora/overlays/diaspora-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diaspora-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/diaspora/conformance/diaspora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diaspora-conformance.yml
- group: design
  href: https://artifacts.apis.io/diaspora/errors/diaspora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diaspora-problem-types.yml
- group: design
  href: https://artifacts.apis.io/diaspora/lifecycle/diaspora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diaspora-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/diaspora/lifecycle/diaspora-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/diaspora-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/diaspora/scopes/diaspora-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/diaspora-scopes.yml
- group: auth
  href: https://artifacts.apis.io/diaspora/authentication/diaspora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diaspora-authentication.yml
- group: auth
  href: https://artifacts.apis.io/diaspora/security/diaspora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diaspora-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/diaspora/security/diaspora-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/diaspora-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/diaspora/security/diaspora-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/diaspora-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/diaspora/conventions/diaspora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diaspora-conventions.yml
- group: operate
  href: https://artifacts.apis.io/diaspora/changelog/diaspora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/diaspora-changelog.yml
- group: design
  href: https://artifacts.apis.io/diaspora/data-model/diaspora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diaspora-data-model.yml
- group: agent
  href: https://artifacts.apis.io/diaspora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/diaspora/terms/diaspora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diaspora-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/diaspora/data-license/diaspora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/diaspora-data-license.yml
created: '2026-07-17'
description: diaspora* is a privacy-aware, decentralized, open source social network, launched in 2010 and released under the AGPL. Rather than running on servers owned by a single company, diaspora* runs as a federated network of independently operated servers called "pods" — anyone can join an existing pod or host their own, and users own their own data. Its "aspects" model lets people organize contacts into groups and control exactly which audience sees each post, alongside hashtags, mentions, reshares, likes, polls, photos and private conversations. Pods federate with each other using the diaspora* federation protocol. Since release 0.9.0.0 the project officially supports third-party applications through a documented JSON REST API at /api/v1 on every pod, authenticated with OpenID Connect Core 1.0 including Dynamic Client Registration — a necessity in a decentralized network where an application cannot pre-register with every pod it might talk to.
image: https://diasporafoundation.org/assets/logo-e280790b46ace035cde8657c606b7b8cf6d925c7313a48f3d53a6340f59d5dfd.png
layout: provider
mcp_servers:
- description: 'A candidate Model Context Protocol tool surface for the diaspora* API. The decentralized design shapes the whole server: a pod host is not configuration that can be baked in once, it is a required par'
  name: Diaspora MCP Server
  slug: diaspora-mcp-yml
modified: '2026-07-20'
name: Diaspora
nav: Providers
network: true
overview: 'Diaspora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Aspects API, Comments API, Contacts API, and 11 more. Tagged areas include Company, Social, Social Network, Decentralized, and Federated.


  The Diaspora catalog on APIs.io includes 1 Spectral governance ruleset.


  Diaspora''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 32 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Diaspora API Rules
  rule_count: 71
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 6
  slug: diaspora-rules
scopes:
- name: Diaspora Scopes
  scope_count: 16
  slug: diaspora-scopes
  summary_line: 16 scopes
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.28
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 47.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/diaspora/diaspora-2026-07-25T211929.png
security:
- kind: authentication
  name: Diaspora Authentication
  slug: diaspora-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Diaspora Domain Security
  slug: diaspora-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Diaspora Vulnerability Disclosure
  slug: diaspora-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: diaspora-connect-to-a-pod
  slug: diaspora-connect-to-a-pod
  url: https://artifacts.apis.io/diaspora/skills/diaspora-connect-to-a-pod.md
- name: diaspora-manage-audience
  slug: diaspora-manage-audience
  url: https://artifacts.apis.io/diaspora/skills/diaspora-manage-audience.md
- name: diaspora-publish-a-post
  slug: diaspora-publish-a-post
  url: https://artifacts.apis.io/diaspora/skills/diaspora-publish-a-post.md
- name: diaspora-read-and-engage
  slug: diaspora-read-and-engage
  url: https://artifacts.apis.io/diaspora/skills/diaspora-read-and-engage.md
slug: diaspora
tags:
- Company
- Social
- Social Network
- Decentralized
- Federated
- Open Source
- Privacy
- Fediverse
- Messaging
- OpenID Connect
website: https://diasporafoundation.org/
---
