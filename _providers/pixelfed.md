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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Pixelfed Agentic Access
  operation_count: 68
  slug: pixelfed-agentic-access
  summary_line: 68 operations · 28 acting
api_count: 1
apis:
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Account management, follow/block/mute operations
  name: Pixelfed Accounts API
  slug: pixelfed-accounts-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Blocked accounts and muted accounts
  name: Pixelfed Blocks and Mutes API
  slug: pixelfed-blocks-and-mutes-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Bookmarked statuses
  name: Pixelfed Bookmarks API
  slug: pixelfed-bookmarks-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Pixelfed-specific photo collections (v1.1)
  name: Pixelfed Collections API
  slug: pixelfed-collections-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Pixelfed-specific direct messaging (v1.1)
  name: Pixelfed Direct Messages API
  slug: pixelfed-direct-messages-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Trending content, suggestions, and directory
  name: Pixelfed Discovery API
  slug: pixelfed-discovery-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Favourited statuses
  name: Pixelfed Favourites API
  slug: pixelfed-favourites-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Pending follow requests
  name: Pixelfed Follow Requests API
  slug: pixelfed-follow-requests-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  conformant_ops: 1
  description: Instance and federation metadata
  name: Pixelfed Instance API
  slug: pixelfed-instance-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: List management and membership
  name: Pixelfed Lists API
  slug: pixelfed-lists-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Media upload and management
  name: Pixelfed Media API
  slug: pixelfed-media-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Notification retrieval and management
  name: Pixelfed Notifications API
  slug: pixelfed-notifications-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Web push subscription management (v1.1)
  name: Pixelfed Push Notifications API
  slug: pixelfed-push-notifications-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Full-text and entity search
  name: Pixelfed Search API
  slug: pixelfed-search-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Creating, reading, and interacting with statuses (posts)
  name: Pixelfed Statuses API
  slug: pixelfed-statuses-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Pixelfed-specific ephemeral stories (v1.1)
  name: Pixelfed Stories API
  slug: pixelfed-stories-api
- baseURL: https://{instance}/api
  baseurl_source: declared
  description: Home, public, tag, and list timelines
  name: Pixelfed Timelines API
  slug: pixelfed-timelines-api
artifact_total: 43
collections:
- collection_type: open
  name: Pixelfed REST Accounts API
  slug: open-pixelfed-accounts-api
- collection_type: open
  name: Pixelfed REST Accounts Blocks and Mutes API
  slug: open-pixelfed-blocks-and-mutes-api
- collection_type: open
  name: Pixelfed REST Accounts Bookmarks API
  slug: open-pixelfed-bookmarks-api
- collection_type: open
  name: Pixelfed REST Accounts Collections API
  slug: open-pixelfed-collections-api
- collection_type: open
  name: Pixelfed REST Accounts Direct Messages API
  slug: open-pixelfed-direct-messages-api
- collection_type: open
  name: Pixelfed REST Accounts Discovery API
  slug: open-pixelfed-discovery-api
- collection_type: open
  name: Pixelfed REST Accounts Favourites API
  slug: open-pixelfed-favourites-api
- collection_type: open
  name: Pixelfed REST Accounts Follow Requests API
  slug: open-pixelfed-follow-requests-api
- collection_type: open
  name: Pixelfed REST Accounts Instance API
  slug: open-pixelfed-instance-api
- collection_type: open
  name: Pixelfed REST Accounts Lists API
  slug: open-pixelfed-lists-api
- collection_type: open
  name: Pixelfed REST Accounts Media API
  slug: open-pixelfed-media-api
- collection_type: open
  name: Pixelfed REST Accounts Notifications API
  slug: open-pixelfed-notifications-api
- collection_type: open
  name: Pixelfed REST Accounts Push Notifications API
  slug: open-pixelfed-push-notifications-api
- collection_type: open
  name: Pixelfed REST Accounts Search API
  slug: open-pixelfed-search-api
- collection_type: open
  name: Pixelfed REST Accounts Statuses API
  slug: open-pixelfed-statuses-api
- collection_type: open
  name: Pixelfed REST Accounts Stories API
  slug: open-pixelfed-stories-api
- collection_type: open
  name: Pixelfed REST Accounts Timelines API
  slug: open-pixelfed-timelines-api
common:
- group: commercial
  href: https://artifacts.apis.io/pixelfed/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/pixelfed/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pixelfed/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://pixelfed.org/blog/
- group: company
  title: ''
  type: Website
  url: https://pixelfed.org
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pixelfed/pixelfed/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pixelfed/pixelfed/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/pixelfed/pixelfed/blob/dev/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/pixelfed/pixelfed/blob/dev/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pixelfed/pixelfed/blob/dev/CONTRIBUTING.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/pixelfed/pixelfed/blob/dev/LICENSE
- group: agent
  href: https://artifacts.apis.io/pixelfed/agentic-access/pixelfed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixelfed-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pixelfed/security/pixelfed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixelfed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pixelfed/authentication/pixelfed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixelfed-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixelfed/scopes/pixelfed-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pixelfed-scopes.yml
created: '2024-01-01'
description: Pixelfed is a decentralized, federated photo-sharing platform and open-source alternative to Instagram. Built on the ActivityPub protocol, it connects with the broader Fediverse — including Mastodon, PeerTube, and other federated networks — while giving users full ownership of their content. Pixelfed exposes a REST API that is broadly compatible with the Mastodon v1/v2 API, covering media uploads, status management, timelines, notifications, follower graphs, direct messages, stories, collections, and administrative functions. Developers can register OAuth2 applications against any public Pixelfed instance and build clients using the same patterns used for Mastodon- compatible apps.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://pixelfed.org/img/logo.svg
jsonld:
- class_count: 0
  name: Pixelfed Context
  property_count: 0
  slug: pixelfed
layout: provider
modified: '2026-10-06'
name: Pixelfed
nav: Providers
network: true
overview: 'Pixelfed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Blocks and Mutes API, Bookmarks API, and 14 more. Tagged areas include Fediverse, ActivityPub, Photo Sharing, Social Media, and Open Source.


  The Pixelfed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixelfed''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 9
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Pixelfed API Rules
  rule_count: 71
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 7
  slug: pixelfed-rules
scopes:
- name: Pixelfed Scopes
  scope_count: 4
  slug: pixelfed-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: base
      contribution: 6.73
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 65.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pixelfed/pixelfed-2026-06-20T191736.png
security:
- kind: authentication
  name: Pixelfed Authentication
  slug: pixelfed-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pixelfed Domain Security
  slug: pixelfed-domain-security
  summary_line: TLSv1.3
slug: pixelfed
tags:
- Fediverse
- ActivityPub
- Photo Sharing
- Social Media
- Open Source
- Decentralized
- Mastodon Compatible
- Federation
website: https://pixelfed.org
---
