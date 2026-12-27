---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agent_skills: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Audius Agentic Access
  operation_count: 207
  slug: audius-agentic-access
  summary_line: 207 operations · 52 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Public REST API for the Audius network. Endpoints cover tracks (metadata, stream, trending), users (profile, followers), playlists, search, and resolve (lookup by URL). API hosts are discovered dynami
  name: Audius REST API
  slug: platform
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: The cid_data API from Audius — 1 operation(s) for cid_data.
  name: Audius Cid Data API
  slug: audius-cid-data-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 0
  description: The coins API from Audius — 9 operation(s) for coins.
  name: Audius Coins API
  slug: audius-coins-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 1
  description: Comment related operations
  name: Audius Comments API
  slug: audius-comments-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: Protocol dashboard wallet users related operations
  name: Audius Dashboard Wallet Users API
  slug: audius-dashboard-wallet-users-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: Developer app related operations
  name: Audius Developer Apps API
  slug: audius-developer-apps-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 3
  description: Events related operations
  name: Audius Events API
  slug: audius-events-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 0
  description: Explore related operations
  name: Audius Explore API
  slug: audius-explore-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: The notifications API from Audius — 2 operation(s) for notifications.
  name: Audius Notifications API
  slug: audius-notifications-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 0
  description: Playlist related operations
  name: Audius Playlists API
  slug: audius-playlists-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 1
  description: Prize claiming related operations
  name: Audius Prizes API
  slug: audius-prizes-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: The reactions API from Audius — 1 operation(s) for reactions.
  name: Audius Reactions API
  slug: audius-reactions-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: Audius Canonical URL resolver
  name: Audius Resolve API
  slug: audius-resolve-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: Rewards related operations
  name: Audius Rewards API
  slug: audius-rewards-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 0
  description: The search API from Audius — 3 operation(s) for search.
  name: Audius Search API
  slug: audius-search-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 0
  description: Tip related operations
  name: Audius Tips API
  slug: audius-tips-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: The transactions API from Audius — 2 operation(s) for transactions.
  name: Audius Transactions API
  slug: audius-transactions-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  conformant_ops: 0
  description: User related operations
  name: Audius Users API
  slug: audius-users-api
- baseURL: https://api.audius.co
  baseurl_source: declared
  description: The wallet API from Audius — 1 operation(s) for wallet.
  name: Audius Wallet API
  slug: audius-wallet-api
- baseURL: https://api.audius.co/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Challenge related operations
  name: Audius Challenges API
  slug: audius-challenges-api
- baseURL: https://api.audius.co/v1
  baseurl_source: declared
  description: The fan_club API from Audius — 2 operation(s) for fan_club.
  name: Audius Fan Club API
  slug: audius-fan-club-api
- baseURL: https://api.audius.co/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Track related operations
  name: Audius Tracks API
  slug: audius-tracks-api
artifact_total: 107
collections:
- collection_type: open
  name: Audius challenges API
  slug: open-audius-challenges-api
- collection_type: open
  name: Audius challenges cid_data API
  slug: open-audius-cid-data-api
- collection_type: open
  name: Audius challenges coins API
  slug: open-audius-coins-api
- collection_type: open
  name: Audius challenges comments API
  slug: open-audius-comments-api
- collection_type: open
  name: Audius challenges dashboard_wallet_users API
  slug: open-audius-dashboard-wallet-users-api
- collection_type: open
  name: Audius challenges developer_apps API
  slug: open-audius-developer-apps-api
- collection_type: open
  name: Audius challenges events API
  slug: open-audius-events-api
- collection_type: open
  name: Audius challenges explore API
  slug: open-audius-explore-api
- collection_type: open
  name: Audius challenges notifications API
  slug: open-audius-notifications-api
- collection_type: open
  name: Audius challenges playlists API
  slug: open-audius-playlists-api
- collection_type: open
  name: Audius challenges prizes API
  slug: open-audius-prizes-api
- collection_type: open
  name: Audius challenges reactions API
  slug: open-audius-reactions-api
- collection_type: open
  name: Audius challenges resolve API
  slug: open-audius-resolve-api
- collection_type: open
  name: Audius challenges rewards API
  slug: open-audius-rewards-api
- collection_type: open
  name: Audius challenges search API
  slug: open-audius-search-api
- collection_type: open
  name: Audius challenges tips API
  slug: open-audius-tips-api
- collection_type: open
  name: Audius challenges tracks API
  slug: open-audius-tracks-api
- collection_type: open
  name: Audius challenges transactions API
  slug: open-audius-transactions-api
- collection_type: open
  name: Audius challenges users API
  slug: open-audius-users-api
- collection_type: open
  name: Audius challenges wallet API
  slug: open-audius-wallet-api
- collection_type: open
  name: Audius API
  slug: open-audius
common:
- group: design
  href: https://artifacts.apis.io/audius/json-ld/audius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audius-context.jsonld
- group: design
  href: https://artifacts.apis.io/audius/vocabulary/audius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audius-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/audius/conformance/audius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audius-conformance.yml
- group: design
  href: https://artifacts.apis.io/audius/rules/audius-rules.yml
  title: ''
  type: Spectral
  url: rules/audius-rules.yml
- group: agent
  href: https://artifacts.apis.io/audius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audius/data-model/audius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audius-data-model.yml
- group: design
  href: https://artifacts.apis.io/audius/errors/audius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audius-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/audius/llms/audius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audius-llms.txt
- group: other
  href: https://artifacts.apis.io/audius/hosts/audius-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audius-hosts.yml
- group: build
  href: https://artifacts.apis.io/audius/integrations/audius-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/audius-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/audius/vendors/audius-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audius-vendors.yml
- group: build
  href: https://artifacts.apis.io/audius/packages/audius-packages.yml
  title: ''
  type: Packages
  url: packages/audius-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.audius.co
- group: operate
  title: ''
  type: StatusPage
  url: https://status.audius.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.audius.co/docs/developers/guides/create-audius-app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.audius.co/
- group: company
  title: ''
  type: Blog
  url: https://audius.co/blog/
- group: other
  href: https://artifacts.apis.io/audius/capabilities/audius-capability-edges.yml
  title: Audius Business Capability Map
  type: CapabilityMap
  url: capabilities/audius-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audius/agentic-access/audius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audius-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/audius/security/audius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/audius/authentication/audius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audius-authentication.yml
- group: auth
  href: https://artifacts.apis.io/audius/scopes/audius-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/audius-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/audius-project
- group: company
  title: ''
  type: Website
  url: https://audius.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audius.co/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audius.co/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.audius.org/
- group: commercial
  href: https://artifacts.apis.io/audius/plans/audius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/audius/rate-limits/audius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/audius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/audius/finops/audius-finops.yml
  title: ''
  type: FinOps
  url: finops/audius-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://audius.co/llms.txt
created: '2026-05-08'
description: Audius is a decentralized, open-source music streaming platform built on the Open Audio Protocol. It provides a public REST API and JavaScript SDK that enable developers to access tracks, users, playlists, search, and resolve functionalities. The platform powers a permissionless music catalog, allowing creators and listeners to build innovative audio experiences while leveraging open-source infrastructure hosted on GitHub.
finops:
- has_sources: true
  method: generated
  name: Audius Finops
  primary_unit: ''
  service_category: Music Streaming
  slug: audius-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/audius.png
json_schemas:
- name: albums_response
  property_count: 8
  slug: audius-albums-response
- name: best_selling_response
  property_count: 9
  slug: audius-best-selling-response
- name: cid_data_response
  property_count: 1
  slug: audius-cid-data-response
- name: claim_rewards_request_body
  property_count: 3
  slug: audius-claim-rewards-request-body
- name: claim_rewards_response
  property_count: 1
  slug: audius-claim-rewards-response
- name: claimed_prizes_response
  property_count: 1
  slug: audius-claimed-prizes-response
- name: coins_volume_leaders_response
  property_count: 1
  slug: audius-coins-volume-leaders-response
- name: collection_library_response
  property_count: 8
  slug: audius-collection-library-response
- name: comment_replies_response
  property_count: 9
  slug: audius-comment-replies-response
- name: create_access_key_response
  property_count: 1
  slug: audius-create-access-key-response
- name: create_coin_request
  property_count: 11
  slug: audius-create-coin-request
- name: create_coin_response
  property_count: 1
  slug: audius-create-coin-response
- name: create_comment_request_body
  property_count: 7
  slug: audius-create-comment-request-body
- name: create_comment_response
  property_count: 4
  slug: audius-create-comment-response
- name: create_developer_app_request_body
  property_count: 4
  slug: audius-create-developer-app-request-body
- name: create_developer_app_response
  property_count: 6
  slug: audius-create-developer-app-response
- name: create_playlist_request_body
  property_count: 23
  slug: audius-create-playlist-request-body
- name: create_reward_code_request
  property_count: 3
  slug: audius-create-reward-code-request
- name: create_reward_code_response
  property_count: 4
  slug: audius-create-reward-code-response
- name: create_track_request_body
  property_count: 44
  slug: audius-create-track-request-body
- name: create_user_request_body
  property_count: 20
  slug: audius-create-user-request-body
- name: dashboard_wallet_users_response
  property_count: 1
  slug: audius-dashboard-wallet-users-response
- name: deactivate_access_key_request_body
  property_count: 1
  slug: audius-deactivate-access-key-request-body
- name: events_response
  property_count: 1
  slug: audius-events-response
- name: following_response
  property_count: 8
  slug: audius-following-response
- name: get_tips_response
  property_count: 8
  slug: audius-get-tips-response
- name: notifications_response
  property_count: 8
  slug: audius-notifications-response
- name: playlist_response
  property_count: 8
  slug: audius-playlist-response
- name: playlist_tracks_response
  property_count: 8
  slug: audius-playlist-tracks-response
- name: playlist_updates_response
  property_count: 8
  slug: audius-playlist-updates-response
- name: playlists_response
  property_count: 8
  slug: audius-playlists-response
- name: prize_claim_request_body
  property_count: 2
  slug: audius-prize-claim-request-body
- name: prize_claim_response
  property_count: 5
  slug: audius-prize-claim-response
- name: prizes_response
  property_count: 1
  slug: audius-prizes-response
- name: react_comment_request_body
  property_count: 2
  slug: audius-react-comment-request-body
- name: reactions
  property_count: 1
  slug: audius-reactions
- name: reward_code_response
  property_count: 2
  slug: audius-reward-code-response
- name: search_autocomplete_response
  property_count: 8
  slug: audius-search-autocomplete-response
- name: search_response
  property_count: 8
  slug: audius-search-response
- name: transaction_history_count_response
  property_count: 8
  slug: audius-transaction-history-count-response
- name: transaction_history_response
  property_count: 8
  slug: audius-transaction-history-response
- name: trending_playlists_response
  property_count: 8
  slug: audius-trending-playlists-response
- name: unclaimed_id_response
  property_count: 1
  slug: audius-unclaimed-id-response
- name: update_coin_request
  property_count: 6
  slug: audius-update-coin-request
- name: update_comment_request_body
  property_count: 4
  slug: audius-update-comment-request-body
- name: update_developer_app_request_body
  property_count: 4
  slug: audius-update-developer-app-request-body
- name: update_playlist_request_body
  property_count: 22
  slug: audius-update-playlist-request-body
- name: update_track_request_body
  property_count: 31
  slug: audius-update-track-request-body
- name: update_user_request_body
  property_count: 21
  slug: audius-update-user-request-body
- name: user_coins_response
  property_count: 1
  slug: audius-user-coins-response
- name: user_comments_response
  property_count: 9
  slug: audius-user-comments-response
- name: write_response
  property_count: 3
  slug: audius-write-response
jsonld:
- class_count: 120
  name: Audius Context
  property_count: 323
  slug: audius-context
layout: provider
modified: '2026-10-06'
name: Audius
nav: Providers
network: true
overview: 'Audius publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Cid Data API, Coins API, Comments API, and 19 more. Tagged areas include Music, Streaming, Decentralized, Web3, and Open Source.


  The Audius catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Audius'' developer surface includes support, getting-started guide, documentation, engineering blog, authentication, and 26 more developer resources.'
plans:
- name: Audius Plans Pricing
  plan_count: 1
  slug: audius-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Audius Rate Limits
  slug: audius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Audius API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 15
  slug: audius-rules
scopes:
- name: Audius Scopes
  scope_count: 2
  slug: audius-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.48
  coverage:
    artifact_dirs: 31
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audius/audius-2026-06-20T172554.png
security:
- kind: authentication
  name: Audius Authentication
  slug: audius-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Audius Domain Security
  slug: audius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: audius-create-and-retrieve-track
  slug: audius-create-and-retrieve-track
  url: https://artifacts.apis.io/audius/skills/audius-create-and-retrieve-track.md
- name: audius-favorite-playlist
  slug: audius-favorite-playlist
  url: https://artifacts.apis.io/audius/skills/audius-favorite-playlist.md
- name: audius-redeem-coin-reward
  slug: audius-redeem-coin-reward
  url: https://artifacts.apis.io/audius/skills/audius-redeem-coin-reward.md
slug: audius
tags:
- Music
- Streaming
- Decentralized
- Web3
- Open Source
- Blockchain
- Audio
website: https://audius.co/
---
