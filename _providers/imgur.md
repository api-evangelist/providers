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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Imgur Agentic Access
  operation_count: 45
  slug: imgur-agentic-access
  summary_line: 45 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: 'Account-scoped data: profile, images, albums, favorites, settings, notifications.'
  name: Imgur Account API
  phrasing_intents:
  - id: getAccount
    intent: Get an account profile
    question: What are the details of a particular Imgur account?
  - id: getAccountImages
    intent: List an account's images
    question: What images has a user uploaded?
  - id: getAccountAlbums
    intent: List an account's albums
    question: Which albums has a user created?
  - id: getAccountComments
    intent: List an account's comments
    question: What has a user commented on?
  - id: getAccountFavorites
    intent: List an account's favorites
    question: Which images has a user favorited?
  - id: getAccountGalleryFavorites
    intent: List an account's gallery favorites
    question: Which gallery submissions has a user favorited?
  - id: getAccountSubmissions
    intent: List an account's submissions
    question: What has a user submitted to Imgur?
  - id: getAccountSettings
    intent: Get an account's settings
    question: What settings are configured on an account?
  phrasing_ops: 11
  slug: imgur-account-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Album creation, retrieval, and image-management operations.
  name: Imgur Album API
  phrasing_intents:
  - id: getAlbum
    intent: Get an album
    question: How do I fetch the title and description of an album?
  - id: deleteAlbum
    intent: Delete an album
    question: How do I delete an album?
  - id: updateAlbum
    intent: Update an album
    question: How do I change the privacy of an album?
  - id: createAlbum
    intent: Create an album
    question: How do I create a new album?
  - id: getAlbumImages
    intent: List the images in an album
    question: Which images are in an album?
  - id: favoriteAlbum
    intent: Favorite an album
    question: How do I favorite an album?
  phrasing_ops: 6
  slug: imgur-album-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: OAuth2 token issuance and refresh.
  name: Imgur Auth API
  phrasing_intents:
  - id: authorizeUser
    intent: Start the OAuth2 authorization flow
    question: How do I send a user to the Imgur login page to grant my app access?
  - id: issueAccessToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: imgur-auth-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Comments on gallery items.
  name: Imgur Comment API
  phrasing_intents:
  - id: getComment
    intent: Get a comment
    question: How do I read a single comment on an Imgur image?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment from an image?
  - id: createComment
    intent: Comment on an image
    question: How do I post a comment on an image?
  - id: replyToComment
    intent: Reply to a comment
    question: How do I reply to someone's comment on an image?
  - id: voteOnComment
    intent: Vote on a comment
    question: How do I upvote or downvote a comment?
  phrasing_ops: 5
  slug: imgur-comment-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Public gallery listing, voting, sharing, and reporting.
  name: Imgur Gallery API
  phrasing_intents:
  - id: getGallery
    intent: Browse the Imgur Gallery
    question: What's trending in the Imgur Gallery right now?
  - id: searchGallery
    intent: Search the Imgur Gallery
    question: How do I find a meme in the Gallery by keyword?
  - id: getGalleryImage
    intent: Get a Gallery image
    question: How do I look up one image from the Gallery?
  - id: getGalleryAlbum
    intent: Get a Gallery album
    question: How do I open a Gallery album?
  - id: voteGalleryItem
    intent: Vote on a Gallery item
    question: How do I upvote or downvote an image in the Gallery?
  - id: reportGalleryItem
    intent: Report a Gallery item
    question: How do I report an offensive image in the Gallery?
  - id: submitImageToGallery
    intent: Submit an image to the Gallery
    question: How do I submit a new image to the Gallery?
  phrasing_ops: 7
  slug: imgur-gallery-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Image upload, retrieval, deletion, favorite, and update operations.
  name: Imgur Image API
  phrasing_intents:
  - id: uploadImage
    intent: Upload an image to Imgur
    question: How do I upload a photo to Imgur?
  - id: getImage
    intent: Get an uploaded image
    question: How do I retrieve an image by its hash?
  - id: deleteImage
    intent: Delete an uploaded image
    question: How do I delete a photo I uploaded?
  - id: updateImage
    intent: Edit an uploaded image's title or description
    question: Can I change the title or description of an image I uploaded?
  - id: favoriteImage
    intent: Favorite an image
    question: How do I favorite an image on Imgur?
  phrasing_ops: 5
  slug: imgur-image-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Meme generation and meme defaults.
  name: Imgur Memegen API
  phrasing_intents:
  - id: getMemeDefaults
    intent: Get the default meme template settings
    question: What default settings does the meme generator use?
  phrasing_ops: 1
  slug: imgur-memegen-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: User notification retrieval and dismissal.
  name: Imgur Notification API
  phrasing_intents:
  - id: getAccountNotifications
    intent: List my account notifications
    question: What notifications have I received on Imgur?
  - id: getNotification
    intent: Get one notification
    question: How do I read a single notification by its ID?
  - id: markNotificationViewed
    intent: Mark a notification as viewed
    question: How do I mark a notification as read?
  phrasing_ops: 3
  slug: imgur-notification-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Tag-based gallery browsing and tagging of gallery items.
  name: Imgur Tags API
  phrasing_intents:
  - id: getDefaultTags
    intent: List default image tags
    question: What are the default tags on Imgur?
  - id: getTagGallery
    intent: Browse images in a tag's gallery
    question: How do I browse the images in a tag's gallery?
  - id: getTagGalleryItem
    intent: View one tagged image
    question: How do I view a single image from a tag's gallery?
  phrasing_ops: 3
  slug: imgur-tags-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: Topic listings and topic galleries.
  name: Imgur Topic API
  phrasing_intents:
  - id: getDefaultTopics
    intent: List default topics
    question: What are the default topics on Imgur?
  - id: getTopicGallery
    intent: Get a topic's gallery
    question: How do I see the gallery for a topic?
  phrasing_ops: 2
  slug: imgur-topic-api
artifact_total: 74
collections:
- collection_type: open
  name: Imgur Account API
  slug: open-imgur-account-api
- collection_type: open
  name: Imgur Album API
  slug: open-imgur-album-api
- collection_type: open
  name: Imgur Auth API
  slug: open-imgur-auth-api
- collection_type: open
  name: Imgur Comment API
  slug: open-imgur-comment-api
- collection_type: open
  name: Imgur Gallery API
  slug: open-imgur-gallery-api
- collection_type: open
  name: Imgur Image API
  slug: open-imgur-image-api
- collection_type: open
  name: Imgur Memegen API
  slug: open-imgur-memegen-api
- collection_type: open
  name: Imgur Notification API
  slug: open-imgur-notification-api
- collection_type: open
  name: Imgur Tags API
  slug: open-imgur-tags-api
- collection_type: open
  name: Imgur Topic API
  slug: open-imgur-topic-api
common:
- group: agent
  href: https://artifacts.apis.io/imgur/agentic-access/imgur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imgur-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/imgur/rules/imgur-rules.yml
  title: ''
  type: Spectral
  url: rules/imgur-rules.yml
- group: design
  href: https://artifacts.apis.io/imgur/rules/imgur-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/imgur-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/imgur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/imgur/data-model/imgur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imgur-data-model.yml
- group: design
  href: https://artifacts.apis.io/imgur/conformance/imgur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgur-conformance.yml
- group: other
  href: https://artifacts.apis.io/imgur/overlays/imgur-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/imgur-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/imgur/well-known/imgur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgur-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgur/hosts/imgur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgur-hosts.yml
- group: build
  href: https://artifacts.apis.io/imgur/integrations/imgur-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/imgur-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/imgur/vendors/imgur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imgur-vendors.yml
- group: build
  href: https://artifacts.apis.io/imgur/packages/imgur-packages.yml
  title: ''
  type: Packages
  url: packages/imgur-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.imgur.com/
- group: auth
  href: https://artifacts.apis.io/imgur/authentication/imgur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgur-authentication.yml
- group: other
  href: https://artifacts.apis.io/imgur/capabilities/imgur-capability-edges.yml
  title: Imgur Business Capability Map
  type: CapabilityMap
  url: capabilities/imgur-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/imgur/overview
- group: commercial
  href: https://artifacts.apis.io/imgur/plans/imgur-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgur-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imgur/rate-limits/imgur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imgur-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imgur/finops/imgur-finops.yml
  title: ''
  type: FinOps
  url: finops/imgur-finops.yml
- group: auth
  href: https://artifacts.apis.io/imgur/security/imgur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgur.com/
- group: start
  title: ''
  type: Portal
  url: https://api.imgur.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.imgur.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgur.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgur.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.imgur.com/
- group: company
  title: ''
  type: Blog
  url: https://imgur.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Imgur
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/imgur
- group: build
  title: imgurpython
  type: SDKs
  url: https://github.com/Imgur/imgurpython
- group: build
  title: Imgur iOS Library
  type: SDKs
  url: https://github.com/Imgur/Hermes
- group: build
  title: Mandible
  type: SDKs
  url: https://github.com/Imgur/mandible
- group: build
  title: Incus
  type: SDKs
  url: https://github.com/Imgur/incus
- group: build
  title: incusjs
  type: SDKs
  url: https://github.com/Imgur/incusjs
- group: build
  title: Imgur.API (.NET)
  type: SDKs
  url: https://github.com/DamienDennehy/Imgur.API
- group: design
  href: https://artifacts.apis.io/imgur/rules/imgur-rules.yml
  title: ''
  type: SpectralRules
  url: rules/imgur-rules.yml
- group: design
  href: https://artifacts.apis.io/imgur/vocabulary/imgur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imgur-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imgur/json-ld/imgur-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imgur-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/imgur/terms/imgur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imgur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imgur/privacy/imgur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imgur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imgur/eligibility/imgur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imgur-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imgur/ai-preferences/imgur-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imgur-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/imgur/data-license/imgur-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imgur-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Imgur's developer documentation at https://apidocs.imgur.com/ is a JavaScript‑rendered Single Page Application, so no OpenAPI/GraphQL/etc. could be fetched.
  evidence:
  - status: 200
    url: https://apidocs.imgur.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: Imgur is a popular image and album hosting platform whose REST API (v3) exposes the full platform — upload, retrieve, vote, comment, gallery, account, tags, topics — over HTTP/JSON. Anonymous reads/writes are supported with a Client-ID; per-user actions use OAuth2 access tokens. Commercial use is routed through RapidAPI's metered tiers.
examples:
- key_count: 2
  name: Imgur Createcomment Example
  slug: imgur-createComment-example
- key_count: 2
  name: Imgur Getaccount Example
  slug: imgur-getAccount-example
- key_count: 2
  name: Imgur Getalbum Example
  slug: imgur-getAlbum-example
- key_count: 2
  name: Imgur Getgallery Example
  slug: imgur-getGallery-example
- key_count: 2
  name: Imgur Getimage Example
  slug: imgur-getImage-example
- key_count: 2
  name: Imgur Getratelimitcredits Example
  slug: imgur-getRateLimitCredits-example
- key_count: 2
  name: Imgur Issueaccesstoken Example
  slug: imgur-issueAccessToken-example
- key_count: 2
  name: Imgur Uploadimage Example
  slug: imgur-uploadImage-example
features:
- description: Anonymous or authenticated upload via binary, base64, or remote URL.
  name: Image Upload
- description: Group images into ordered, privacy-aware collections.
  name: Albums
- description: Hot / top / user sections with sort and time windows.
  name: Public Gallery
- description: Threaded comments and up/down voting on gallery items.
  name: Comments & Voting
- description: Folksonomy tagging and editor-curated topic channels.
  name: Tags & Topics
- description: Generate memes from default templates.
  name: Meme Generation
- description: Per-user notification feed for replies, followers, and gallery events.
  name: Notifications
- description: GET /3/credits returns current client and user quota usage.
  name: Rate-Limit Introspection
finops:
- has_sources: false
  method: generated
  name: Imgur Finops
  primary_unit: ''
  service_category: ''
  slug: imgur-finops
  template: true
image: https://s.imgur.com/images/favicon-152.png
integrations:
- description: Imgur grew up alongside Reddit; Reddit posts frequently embed Imgur links.
  name: Reddit
- description: Many Discord bots use Imgur for ephemeral image storage.
  name: Discord
- description: Popular Windows screenshot tool uploads directly to Imgur via Client-ID.
  name: ShareX
- description: Commercial Imgur API access is routed through RapidAPI's marketplace.
  name: RapidAPI
- description: Official and community SDKs cover Python, .NET, Swift, and Go ecosystems.
  name: imgurpython, Imgur.API, Hermes
json_schemas:
- name: Imgur OAuth2 Access Token
  property_count: 7
  slug: imgur-access-token
- name: Imgur Account
  property_count: 13
  slug: imgur-account
- name: Imgur Album
  property_count: 22
  slug: imgur-album
- name: Imgur Comment
  property_count: 16
  slug: imgur-comment
- name: Imgur Gallery Item
  property_count: 23
  slug: imgur-gallery-item
- name: Imgur Image
  property_count: 27
  slug: imgur-image
- name: Imgur Tag
  property_count: 14
  slug: imgur-tag
json_structures:
- name: Imgur Account Structure
  property_count: 0
  slug: imgur-account-structure
- name: Imgur Album Structure
  property_count: 0
  slug: imgur-album-structure
- name: Imgur Comment Structure
  property_count: 0
  slug: imgur-comment-structure
- name: Imgur Gallery Item Structure
  property_count: 0
  slug: imgur-gallery-item-structure
- name: Imgur Image Structure
  property_count: 0
  slug: imgur-image-structure
jsonld:
- class_count: 20
  name: Imgur Context
  property_count: 13
  slug: imgur-context
layout: provider
modified: '2026-05-30'
name: Imgur
nav: Providers
network: true
overview: 'Imgur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Album API, Auth API, and 7 more. Tagged areas include Photography, Image, Image Hosting, Albums, and Gallery.


  The Imgur catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Imgur''s developer surface includes authentication, developer portal, documentation, support, engineering blog, Stack Overflow tag, and 37 more developer resources.'
plans:
- name: Imgur Plans Pricing
  plan_count: 4
  slug: imgur-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: Imgur Rate Limits
  slug: imgur-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Imgur — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: imgur-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Imgur API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: imgur-rules
scopes:
- name: Imgur Scopes
  scope_count: 0
  slug: imgur-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.17
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 67.5
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imgur/imgur-2026-06-20T183301.png
security:
- kind: authentication
  name: Imgur Authentication
  slug: imgur-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Imgur Domain Security
  slug: imgur-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: imgur-album-crud
  slug: imgur-album-crud
  url: https://artifacts.apis.io/imgur/skills/imgur-album-crud.md
- name: imgur-gallery-search-and-view
  slug: imgur-gallery-search-and-view
  url: https://artifacts.apis.io/imgur/skills/imgur-gallery-search-and-view.md
- name: imgur-get-notifications
  slug: imgur-get-notifications
  url: https://artifacts.apis.io/imgur/skills/imgur-get-notifications.md
slug: imgur
solutions:
- description: Client-ID based, non-commercial use within daily/hourly quotas at $0.
  name: Free Anonymous Tier
- description: Per-user authenticated access for apps acting on behalf of an Imgur user.
  name: OAuth2 User Tier
- description: Basic / Pro / Ultra / Mega tiers on RapidAPI for commercial use cases.
  name: RapidAPI Commercial Tiers
tags:
- Photography
- Image
- Image Hosting
- Albums
- Gallery
- Social
- Memes
- Content Sharing
- Public APIs
use_cases:
- description: Apps and forums offload image hosting to Imgur's free Client-ID tier.
  name: User-Generated Content Hosting
- description: Bots and Discord/Reddit integrations upload generated images on the fly.
  name: Meme & Social Content Pipelines
- description: Desktop tools (ShareX, Greenshot) push screenshots to anonymous Imgur links.
  name: Screenshot Sharing
- description: iOS/Android apps use the iOS/Android SDKs to upload user photos.
  name: Mobile App Image Pipelines
- description: Editors fetch hot/top gallery feeds to surface trending images on third-party sites.
  name: Gallery Content Curation
website: https://imgur.com/
---
