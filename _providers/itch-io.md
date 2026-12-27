---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Itch.io Agentic Access
  operation_count: 36
  slug: itch-io-agentic-access
  summary_line: 36 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Authentication operations
  name: Itch.io Auth API
  phrasing_intents:
  - id: loginWithPassword
    intent: Log in with username and password
    question: How do I sign in to itch.io with my username and password?
  - id: totpVerify
    intent: Verify a TOTP code
    question: How do I complete two-factor authentication after the first login step?
  phrasing_ops: 2
  slug: itch-io-auth-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Operations related to wharf builds
  name: Itch.io Builds API
  phrasing_intents:
  - id: listUploadBuilds
    intent: List builds of an upload
    question: What builds exist for a game upload?
  - id: getBuild
    intent: Get a build's details
    question: How do I look up one build by its ID?
  - id: getBuildUpgradePath
    intent: Find the path from one build to another
    question: How do I go from an older build to a newer one?
  - id: getBuildScannedArchive
    intent: Get a build's scanned archive metadata
    question: What did the archive scanner find on a build?
  phrasing_ops: 4
  slug: itch-io-builds-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Operations related to game bundles
  name: Itch.io Bundles API
  phrasing_intents:
  - id: getBundleGames
    intent: List the games in a bundle
    question: Which games are included in a bundle I own?
  - id: claimBundleGame
    intent: Claim a download key for a bundle game
    question: How do I get a download key for a game I bought in a bundle?
  phrasing_ops: 2
  slug: itch-io-bundles-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Operations related to user game collections
  name: Itch.io Collections API
  phrasing_intents:
  - id: getCollection
    intent: Get a collection
    question: How do I look up a collection by its ID?
  - id: getCollectionGames
    intent: List the games in a collection
    question: Which games are in a particular collection?
  phrasing_ops: 2
  slug: itch-io-collections-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: The Downloads API from Itch.io — 1 operation(s) for downloads.
  name: Itch.io Downloads API
  phrasing_intents:
  - id: newDownloadSession
    intent: Start a download session for a game
    question: How do I get accurate download analytics for a game?
  phrasing_ops: 1
  slug: itch-io-downloads-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Operations related to itch.io game pages
  name: Itch.io Games API
  phrasing_intents:
  - id: getGame
    intent: Get a game by ID
    question: How do I look up a game's details from its ID?
  phrasing_ops: 1
  slug: itch-io-games-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Operations related to the authenticated user's profile
  name: Itch.io Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get my own itch.io profile
    question: What account details does my API key belong to?
  - id: listProfileGames
    intent: List games I develop
    question: Which games can I edit as a developer?
  - id: listProfileOwnedKeys
    intent: List my download keys
    question: Which download keys do I own?
  - id: listProfileCollections
    intent: List my collections
    question: What collections are linked to my account?
  - id: listProfileOwnedBundles
    intent: List bundles I own
    question: Which bundles has my account purchased?
  - id: listProfileBuilds
    intent: List builds across my games
    question: What builds have I uploaded across all my games?
  phrasing_ops: 6
  slug: itch-io-profile-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Search operations
  name: Itch.io Search API
  phrasing_intents:
  - id: searchGames
    intent: Search published games
    question: How do I find itch.io games by keyword?
  - id: searchUsers
    intent: Search itch.io users
    question: How do I find a developer or user by name?
  phrasing_ops: 2
  slug: itch-io-search-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Operations related to game uploads and downloads
  name: Itch.io Uploads API
  phrasing_intents:
  - id: listGameUploads
    intent: List a game's uploads
    question: Which files have been uploaded for my game?
  - id: getUpload
    intent: Get an upload
    question: What are the details of one upload?
  - id: listUploadBuilds
    intent: List builds of an upload
    question: What builds exist for a file upload?
  - id: getUploadScannedArchive
    intent: Get scanned archive metadata for an upload
    question: What did the virus scan find for a file upload?
  phrasing_ops: 4
  slug: itch-io-uploads-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: User lookup operations
  name: Itch.io Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  phrasing_ops: 1
  slug: itch-io-users-api
- baseURL: https://api.itch.io
  baseurl_source: declared
  description: Wharf build infrastructure operations (butler/CI integration)
  name: Itch.io Wharf API
  phrasing_intents:
  - id: wharfStatus
    intent: Check the Wharf build infrastructure status
    question: Is the Wharf build infrastructure up right now?
  - id: listChannels
    intent: List a game's Wharf channels
    question: Which channels exist for a game on Wharf?
  - id: getChannel
    intent: Get a Wharf channel
    question: What are the details of one channel on a game?
  - id: createBuild
    intent: Create a Wharf build
    question: How do I push a new build for a game?
  - id: getWharfBuild
    intent: Get a Wharf build
    question: What are the details of a build by its ID?
  - id: listBuildFiles
    intent: List files in a Wharf build
    question: Which files are in a build?
  - id: createBuildFile
    intent: Add a file entry to a Wharf build
    question: How do I register a new file for a build?
  - id: finalizeBuildFile
    intent: Finalize a Wharf build file upload
    question: How do I confirm a file upload for a build?
  phrasing_ops: 12
  slug: itch-io-wharf-api
artifact_total: 37
collections:
- collection_type: open
  name: Itch.io Auth API
  slug: open-itch-io-auth-api
- collection_type: open
  name: Itch.io Auth Builds API
  slug: open-itch-io-builds-api
- collection_type: open
  name: Itch.io Auth Bundles API
  slug: open-itch-io-bundles-api
- collection_type: open
  name: Itch.io Auth Collections API
  slug: open-itch-io-collections-api
- collection_type: open
  name: Itch.io Auth Downloads API
  slug: open-itch-io-downloads-api
- collection_type: open
  name: Itch.io Auth Games API
  slug: open-itch-io-games-api
- collection_type: open
  name: Itch.io Auth Profile API
  slug: open-itch-io-profile-api
- collection_type: open
  name: Itch.io Auth Search API
  slug: open-itch-io-search-api
- collection_type: open
  name: Itch.io Auth Uploads API
  slug: open-itch-io-uploads-api
- collection_type: open
  name: Itch.io Auth Users API
  slug: open-itch-io-users-api
- collection_type: open
  name: Itch.io Auth Wharf API
  slug: open-itch-io-wharf-api
common:
- group: other
  href: https://artifacts.apis.io/itch-io/capabilities/itch-io-capability-edges.yml
  title: Itch.io Business Capability Map
  type: CapabilityMap
  url: capabilities/itch-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/itch-io/agentic-access/itch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itch-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/itch-io/security/itch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itch-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/itch-io/authentication/itch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itch-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://itch.io
- group: docs
  title: ''
  type: Documentation
  url: https://itch.io/docs/api/overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/itchio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itchio
- group: company
  title: ''
  type: Blog
  url: https://itch.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://itch.io/docs/creators/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/itch-io-status
- group: other
  title: ''
  type: X
  url: https://twitter.com/itchio
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/itch-io/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/itch-io/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/itch-io/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: Itch.io is an indie game marketplace and community platform where developers can publish, sell, and distribute games, assets, and creative tools. Its REST API provides authenticated access to game metadata, developer profile information, bundle and download key management, purchase verification, community ratings, and game distribution data. The API supports OAuth 2.0 implicit flow and API key authentication to enable integrations with developer tools, game launchers, and third-party services.
examples:
- key_count: 1
  name: Get Profile
  slug: get-profile
- key_count: 1
  name: List Game Uploads
  slug: list-game-uploads
- key_count: 1
  name: List Profile Games
  slug: list-profile-games
- key_count: 1
  name: Wharf Channel
  slug: wharf-channel
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/itch-io.png
json_schemas:
- name: Build
  property_count: 12
  slug: build
- name: Game
  property_count: 23
  slug: game
- name: Upload
  property_count: 15
  slug: upload
- name: User
  property_count: 8
  slug: user
layout: provider
modified: '2026-06-13'
name: Itch.io
nav: Providers
network: true
overview: 'Itch.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Builds API, Bundles API, and 8 more. Tagged areas include Games, Indie Games, Game Distribution, Game Marketplace, and Developers.


  The Itch.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Itch.io''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 5
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Itch.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: itch-io-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 59.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itch-io/itch-io-2026-08-17T123919.png
security:
- kind: authentication
  name: Itch.io Authentication
  slug: itch-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Itch.io Domain Security
  slug: itch-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: itch-io
tags:
- Games
- Indie Games
- Game Distribution
- Game Marketplace
- Developers
website: https://itch.io
---
