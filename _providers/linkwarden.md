---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: true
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
    openapi_examples: partial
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 4
  name: Linkwarden Agentic Access
  operation_count: 62
  slug: linkwarden-agentic-access
  summary_line: 62 operations · 33 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Linkwarden's public REST API for managing bookmarks, archives, collections, and user settings.
  name: Linkwarden API
  slug: linkwarden-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Archives API from Linkwarden — 2 operation(s) for archives.
  name: Linkwarden Archives API
  phrasing_intents:
  - id: getApiV1ArchivesByLinkId
    intent: Download an archived capture of a link
    question: How do I get the archived PNG, PDF or HTML of a saved link?
  - id: postApiV1ArchivesByLinkId
    intent: Replace an archived capture of a link
    question: How do I upload a new PNG or PDF capture for a link?
  - id: postApiV1Archives
    intent: Archive a file and create a link
    question: How do I upload an archive file and create a new link for it?
  phrasing_ops: 3
  slug: linkwarden-archives-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Auth API from Linkwarden — 3 operation(s) for auth.
  name: Linkwarden Auth API
  phrasing_intents:
  - id: postApiV1AuthForgotPassword
    intent: Send a password reset email
    question: How do I send a password reset link to a user?
  - id: postApiV1AuthResetPassword
    intent: Reset a user's password with a token
    question: How do I set a new password after a user clicks a reset link?
  - id: postApiV1AuthVerifyEmail
    intent: Verify a user's email address
    question: How do I confirm a user's email after they click the verification link?
  phrasing_ops: 3
  slug: linkwarden-auth-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Avatar API from Linkwarden — 1 operation(s) for avatar.
  name: Linkwarden Avatar API
  phrasing_intents:
  - id: getApiV1AvatarById
    intent: Get a user's avatar
    question: How do I fetch the profile picture of a Linkwarden user?
  phrasing_ops: 1
  slug: linkwarden-avatar-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Collections API from Linkwarden — 2 operation(s) for collections.
  name: Linkwarden Collections API
  phrasing_intents:
  - id: getAllCollections
    intent: List all collections
    question: What collections do I have in Linkwarden?
  - id: getCollectionById
    intent: Get a collection
    question: How do I look up one collection by its ID?
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection?
  - id: updateCollection
    intent: Update a collection
    question: Can I rename or recolor an existing collection?
  - id: deleteCollectionById
    intent: Delete a collection
    question: How do I delete a collection?
  phrasing_ops: 5
  slug: linkwarden-collections-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Config API from Linkwarden — 1 operation(s) for config.
  name: Linkwarden Config API
  phrasing_intents:
  - id: getApiV1Config
    intent: Get the public runtime configuration
    question: Which public configuration values does the Linkwarden client use?
  phrasing_ops: 1
  slug: linkwarden-config-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Dashboard API from Linkwarden — 2 operation(s) for dashboard.
  name: Linkwarden Dashboard API
  phrasing_intents:
  - id: getDashboard
    intent: Get dashboard data (v1)
    question: What does my dashboard look like with the v1 endpoint?
  - id: getDashboardV2
    intent: Get the user's dashboard data
    question: What summary data appears on the Linkwarden dashboard?
  - id: updateDashboardLayoutV2
    intent: Set the dashboard layout (v2)
    question: How do I change the sections on my dashboard?
  phrasing_ops: 3
  slug: linkwarden-dashboard-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Favicon API from Linkwarden — 1 operation(s) for favicon.
  name: Linkwarden Favicon API
  phrasing_intents:
  - id: getApiV1GetFavicon
    intent: Get a favicon for a URL
    question: How do I get the favicon for a website?
  phrasing_ops: 1
  slug: linkwarden-favicon-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Highlights API from Linkwarden — 2 operation(s) for highlights.
  name: Linkwarden Highlights API
  phrasing_intents:
  - id: postApiV1Highlights
    intent: Highlight text on a link
    question: How do I mark a passage on a saved link with a color?
  - id: deleteApiV1HighlightsById
    intent: Delete a highlight
    question: How do I remove a highlight I added?
  phrasing_ops: 2
  slug: linkwarden-highlights-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Links API from Linkwarden — 5 operation(s) for links.
  name: Linkwarden Links API
  phrasing_intents:
  - id: getApiV1Links
    intent: List saved links (deprecated)
    question: How do I list all my saved links with the older links endpoint?
  - id: createLink
    intent: Save a new link
    question: How do I save a new bookmarked link with tags?
  - id: bulkUpdateLinks
    intent: Update many links at once
    question: Can I change the tags on a batch of links in one request?
  - id: deleteLinks
    intent: Delete several links
    question: How do I remove a list of links by their IDs?
  - id: getLink
    intent: Get one saved link
    question: What URL and tags are stored for a specific link?
  - id: updateLink
    intent: Edit a saved link
    question: How do I change the URL or description of an existing link?
  - id: deleteLink
    intent: Delete one saved link
    question: How do I remove a single bookmark I no longer use?
  - id: archiveLink
    intent: Archive a link
    question: How do I archive a link so it's still stored but hidden?
  phrasing_ops: 10
  slug: linkwarden-links-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Logins API from Linkwarden — 1 operation(s) for logins.
  name: Linkwarden Logins API
  phrasing_intents:
  - id: getLoginConfiguration
    intent: Get the login configuration
    question: What login configuration does the application use?
  phrasing_ops: 1
  slug: linkwarden-logins-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Migration API from Linkwarden — 1 operation(s) for migration.
  name: Linkwarden Migration API
  phrasing_intents:
  - id: getApiV1Migration
    intent: Get migration data
    question: What user data, collections and links are included in a migration?
  - id: postApiV1Migration
    intent: Import data for migration
    question: How do I import my bookmarks into Linkwarden from another service?
  phrasing_ops: 2
  slug: linkwarden-migration-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Preserved API from Linkwarden — 2 operation(s) for preserved.
  name: Linkwarden Preserved API
  phrasing_intents:
  - id: getApiV1PreservedToken
    intent: Get a short-lived preserved format URL
    question: How do I get a signed URL to load an archived format?
  - id: getApiV1PreservedView
    intent: Stream an archived format
    question: How do I stream the archived format of a link?
  phrasing_ops: 2
  slug: linkwarden-preserved-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Public API from Linkwarden — 5 operation(s) for public.
  name: Linkwarden Public API
  phrasing_intents:
  - id: getApiV1PublicCollectionsLinks
    intent: List links in a public collection
    question: How do I list the links saved in a public collection?
  - id: getApiV1PublicCollectionsTags
    intent: List tags used in a public collection
    question: What tags are used in a public collection?
  - id: getApiV1PublicUsersById
    intent: Get a public user profile
    question: How do I look up a public user by ID?
  - id: getApiV1PublicLinksById
    intent: Get a public link
    question: How do I fetch one public link by its ID?
  - id: getApiV1PublicCollectionsById
    intent: Get a public collection
    question: How do I fetch a public collection by its ID?
  phrasing_ops: 5
  slug: linkwarden-public-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The RSS API from Linkwarden — 2 operation(s) for rss.
  name: Linkwarden RSS API
  phrasing_intents:
  - id: getApiV1Rss
    intent: List RSS subscriptions
    question: Which RSS feeds am I subscribed to?
  - id: postApiV1Rss
    intent: Subscribe to an RSS feed
    question: How do I add a new RSS feed to my subscriptions?
  - id: deleteApiV1RssById
    intent: Delete an RSS subscription
    question: How do I unsubscribe from an RSS feed?
  phrasing_ops: 3
  slug: linkwarden-rss-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Search API from Linkwarden — 1 operation(s) for search.
  name: Linkwarden Search API
  phrasing_intents:
  - id: getApiV1Search
    intent: Search saved links
    question: How do I find links I saved in Linkwarden?
  phrasing_ops: 1
  slug: linkwarden-search-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Session API from Linkwarden — 1 operation(s) for session.
  name: Linkwarden Session API
  phrasing_intents:
  - id: postApiV1Session
    intent: Log in and create a session
    question: How do I log in to Linkwarden and create a session?
  phrasing_ops: 1
  slug: linkwarden-session-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Tags API from Linkwarden — 2 operation(s) for tags.
  name: Linkwarden Tags API
  phrasing_intents:
  - id: getTags
    intent: List tags
    question: What tags exist in my Linkwarden account?
  - id: createTags
    intent: Create or update tags in bulk
    question: How do I create several new tags at once?
  - id: deleteTagsBulk
    intent: Delete tags in bulk
    question: How do I delete many tags at once?
  - id: getTag
    intent: Get a tag
    question: What is the name and metadata of a single tag?
  - id: updateTag
    intent: Rename a tag
    question: How do I rename an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I delete a single tag?
  phrasing_ops: 6
  slug: linkwarden-tags-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Tokens API from Linkwarden — 2 operation(s) for tokens.
  name: Linkwarden Tokens API
  phrasing_intents:
  - id: getTokens
    intent: List my personal tokens
    question: Which personal tokens have I created?
  - id: createToken
    intent: Create a personal token
    question: How do I create a personal token with an expiry?
  - id: revokeToken
    intent: Revoke a personal token
    question: How do I revoke a personal token I no longer use?
  phrasing_ops: 3
  slug: linkwarden-tokens-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Users API from Linkwarden — 4 operation(s) for users.
  name: Linkwarden Users API
  phrasing_intents:
  - id: getUsers
    intent: List all users
    question: Who are all the users in Linkwarden?
  - id: createUser
    intent: Create a new user
    question: How do I register a new user?
  - id: getCurrentUser
    intent: Get the current user
    question: What account am I signed in as?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up a user's profile by ID?
  - id: updateUser
    intent: Update a user's account details
    question: How do I change my username or email in Linkwarden?
  - id: deleteUser
    intent: Delete a user account
    question: How do I permanently delete a user and their data?
  - id: updateUserPreference
    intent: Update a user's reading preferences
    question: How do I change the theme or font for a user's reading view?
  phrasing_ops: 7
  slug: linkwarden-users-api
- baseURL: https://api.linkwarden.app
  baseurl_source: declared
  description: The Worker API from Linkwarden — 2 operation(s) for worker.
  name: Linkwarden Worker API
  phrasing_intents:
  - id: getApiV1Worker
    intent: Get preservation and indexing queue stats
    question: How many files are waiting to be preserved or indexed?
  - id: deleteApiV1WorkerPreservation
    intent: Reset preserved data in bulk
    question: How do I clear all preserved files across every link?
  phrasing_ops: 2
  slug: linkwarden-worker-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/linkwarden/agentic-access/linkwarden-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkwarden-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkwarden/plans/linkwarden-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkwarden-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkwarden/rules/linkwarden-rules.yml
  title: ''
  type: Spectral
  url: rules/linkwarden-rules.yml
- group: design
  href: https://artifacts.apis.io/linkwarden/json-ld/linkwarden-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkwarden-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkwarden/vocabulary/linkwarden-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkwarden-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkwarden/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkwarden/data-model/linkwarden-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkwarden-data-model.yml
- group: design
  href: https://artifacts.apis.io/linkwarden/errors/linkwarden-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkwarden-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkwarden/conformance/linkwarden-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkwarden-conformance.yml
- group: other
  href: https://artifacts.apis.io/linkwarden/hosts/linkwarden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkwarden-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkwarden/vendors/linkwarden-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkwarden-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkwarden.app/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkwarden.app/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://cloud.linkwarden.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://linkwarden.app/blog/releases/2.6
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linkwarden.app/getting-started/apple-shortcut
- group: auth
  href: https://artifacts.apis.io/linkwarden/authentication/linkwarden-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkwarden-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkwarden/security/linkwarden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkwarden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkwarden.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linkwarden.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://linkwarden.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://linkwarden.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linkwarden
- group: commercial
  href: https://artifacts.apis.io/linkwarden/terms/linkwarden-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linkwarden-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linkwarden/privacy/linkwarden-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linkwarden-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linkwarden/eligibility/linkwarden-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linkwarden-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/linkwarden/data-license/linkwarden-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linkwarden-data-license.yml
created: '2026-10-28'
description: Linkwarden provides an open-source, self‑hostable bookmark manager that lets users collect, read, annotate, and fully preserve web content. It offers full‑page archival, tagging, search, and sharing features, targeting individuals and teams who need a reliable, privacy‑focused solution for organizing online resources. The platform is built with modern web technologies and can be deployed on personal servers or cloud environments, ensuring data ownership and control.
finops:
- has_sources: true
  method: derived
  name: Linkwarden Finops
  primary_unit: seat
  service_category: ''
  slug: linkwarden-finops
  template: false
image: https://linkwarden.app/og-image.jpg
jsonld:
- class_count: 5
  name: Linkwarden Context
  property_count: 37
  slug: linkwarden-context
layout: provider
modified: '2026-10-28'
name: Linkwarden
nav: Providers
network: true
overview: 'Linkwarden publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Archives API, Auth API, Avatar API, and 18 more. Tagged areas include Company, Bookmarking, Open Source, Self-Hosted, and Productivity.


  The Linkwarden catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Linkwarden''s developer surface includes changelog, getting-started guide, authentication, documentation, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Linkwarden Plans Pricing
  plan_count: 3
  slug: linkwarden-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Linkwarden API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 5
  slug: linkwarden-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/linkwarden/linkwarden-2026-11-03T134925.png
security:
- kind: authentication
  name: Linkwarden Authentication
  slug: linkwarden-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Linkwarden Domain Security
  slug: linkwarden-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: linkwarden-create-and-get-link
  slug: linkwarden-create-and-get-link
  url: https://artifacts.apis.io/linkwarden/skills/linkwarden-create-and-get-link.md
- name: linkwarden-manage-tags
  slug: linkwarden-manage-tags
  url: https://artifacts.apis.io/linkwarden/skills/linkwarden-manage-tags.md
- name: linkwarden-manage-tokens
  slug: linkwarden-manage-tokens
  url: https://artifacts.apis.io/linkwarden/skills/linkwarden-manage-tokens.md
slug: linkwarden
tags:
- Company
- Bookmarking
- Open Source
- Self-Hosted
- Productivity
website: https://linkwarden.app/
---
