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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: 7digital Agentic Access
  operation_count: 107
  slug: 7digital-agentic-access
  summary_line: 107 operations · 24 acting
api_count: 23
apis:
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Browse, search, chart, and resolve 7digital artists and their releases.
  name: 7digital Artists API
  slug: 7digital-artists-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Manage purchase baskets, apply vouchers, and complete PayPal checkout.
  name: 7digital Basket API
  slug: 7digital-basket-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Resolve catalogue entities (artist, release) from 7digital web URLs.
  name: 7digital Catalogue API
  slug: 7digital-catalogue-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Bulk media transfer for content delivery / catalogue ingestion partners.
  name: 7digital Content Delivery API
  slug: 7digital-content-delivery-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Download a previously purchased track or release (ZIP or single-file).
  name: 7digital Download Purchases API
  slug: 7digital-download-purchases-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: List 7digital editorial features, banners, and curated content slots.
  name: 7digital Editorial API
  slug: 7digital-editorial-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Lean-back, ruleset-governed (DMCA, GVL) radio listening sessions.
  name: 7digital Interactive Radio API
  slug: 7digital-interactive-radio-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Stream / preview / subscription play reporting required for licensor royalty calculations.
  name: 7digital Logging API
  slug: 7digital-logging-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Authorise, list, and inspect devices registered for offline subscription playback.
  name: 7digital Offline Devices API
  slug: 7digital-offline-devices-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Payment metadata — supported card types and voucher details.
  name: 7digital Payment API
  slug: 7digital-payment-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Partner-level playlist management — create, list, update and add tracks.
  name: 7digital Playlists API
  slug: 7digital-playlists-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Browse, search, recommend, and chart 7digital releases (albums, singles, EPs).
  name: 7digital Releases API
  slug: 7digital-releases-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Log sales, log refunds, and manage a user's locker of purchased content.
  name: 7digital Sales API
  slug: 7digital-sales-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: HLS and HTTP Progressive streaming for previews, catalogue, locker and subscriber playback.
  name: 7digital Streaming API
  slug: 7digital-streaming-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Notify the platform of subscription state — required for royalty + entitlement.
  name: 7digital Subscriptions API
  slug: 7digital-subscriptions-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: List the curated tag vocabulary used across the 7digital catalogue.
  name: 7digital Tags API
  slug: 7digital-tags-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: List supported countries / sales territories.
  name: 7digital Territories API
  slug: 7digital-territories-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Search, chart, and look up 7digital track metadata.
  name: 7digital Tracks API
  slug: 7digital-tracks-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Localised translation bundles for the 7digital catalogue.
  name: 7digital Translations API
  slug: 7digital-translations-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Per-user account operations — locker, purchases, payment cards, subscriptions, signup.
  name: 7digital User API
  slug: 7digital-user-api
- baseURL: https://api.7digital.com
  baseurl_source: contract
  description: Create and manage user accounts on the partner's behalf.
  name: 7digital User Management API
  slug: 7digital-user-management-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Partner-scoped user directory operations — find and update users.
  name: 7digital Users API
  slug: 7digital-users-api
- baseURL: https://api.7digital.com/1.2
  baseurl_source: declared
  description: Resolve an end-user's country from an IP address.
  name: 7digital IP Lookup API
  slug: 7digital-ip-lookup-api
artifact_total: 315
asyncapis:
- description: ''
  name: 7Digital Webhooks
  slug: 7digital-webhooks
collections:
- collection_type: postman
  name: 7digital Artists API
  slug: postman-7digital-artists-api
- collection_type: postman
  name: 7digital Artists Basket API
  slug: postman-7digital-basket-api
- collection_type: postman
  name: 7digital Artists Catalogue API
  slug: postman-7digital-catalogue-api
- collection_type: postman
  name: 7digital Artists Content Delivery API
  slug: postman-7digital-content-delivery-api
- collection_type: postman
  name: 7digital Artists Download Purchases API
  slug: postman-7digital-download-purchases-api
- collection_type: postman
  name: 7digital Artists Editorial API
  slug: postman-7digital-editorial-api
- collection_type: postman
  name: 7digital Artists Interactive Radio API
  slug: postman-7digital-interactive-radio-api
- collection_type: postman
  name: 7digital Artists IpLookup API
  slug: postman-7digital-iplookup-api
- collection_type: postman
  name: 7digital Artists Logging API
  slug: postman-7digital-logging-api
- collection_type: postman
  name: 7digital Artists Offline Devices API
  slug: postman-7digital-offline-devices-api
- collection_type: postman
  name: 7digital Artists Payment API
  slug: postman-7digital-payment-api
- collection_type: postman
  name: 7digital Artists Playlists API
  slug: postman-7digital-playlists-api
- collection_type: postman
  name: 7digital Artists Releases API
  slug: postman-7digital-releases-api
- collection_type: postman
  name: 7digital Artists Sales API
  slug: postman-7digital-sales-api
- collection_type: postman
  name: 7digital Artists Streaming API
  slug: postman-7digital-streaming-api
- collection_type: postman
  name: 7digital Artists Subscriptions API
  slug: postman-7digital-subscriptions-api
- collection_type: postman
  name: 7digital Artists Tags API
  slug: postman-7digital-tags-api
- collection_type: postman
  name: 7digital Artists Territories API
  slug: postman-7digital-territories-api
- collection_type: postman
  name: 7digital Artists Tracks API
  slug: postman-7digital-tracks-api
- collection_type: postman
  name: 7digital Artists Translations API
  slug: postman-7digital-translations-api
- collection_type: postman
  name: 7digital Artists User API
  slug: postman-7digital-user-api
- collection_type: postman
  name: 7digital Artists User Management API
  slug: postman-7digital-user-management-api
- collection_type: postman
  name: 7digital Artists Users API
  slug: postman-7digital-users-api
- collection_type: open
  name: 7digital API
  slug: open-7digital-api
- collection_type: open
  name: 7digital Artists API
  slug: open-7digital-artists-api
- collection_type: open
  name: 7digital Artists Basket API
  slug: open-7digital-basket-api
- collection_type: open
  name: 7digital Artists Catalogue API
  slug: open-7digital-catalogue-api
- collection_type: open
  name: 7digital Artists Content Delivery API
  slug: open-7digital-content-delivery-api
- collection_type: open
  name: 7digital Artists Download Purchases API
  slug: open-7digital-download-purchases-api
- collection_type: open
  name: 7digital Artists Editorial API
  slug: open-7digital-editorial-api
- collection_type: open
  name: 7digital Artists Interactive Radio API
  slug: open-7digital-interactive-radio-api
- collection_type: open
  name: 7digital Artists IpLookup API
  slug: open-7digital-iplookup-api
- collection_type: open
  name: 7digital Artists Logging API
  slug: open-7digital-logging-api
- collection_type: open
  name: 7digital Artists Offline Devices API
  slug: open-7digital-offline-devices-api
- collection_type: open
  name: 7digital Artists Payment API
  slug: open-7digital-payment-api
- collection_type: open
  name: 7digital Artists Playlists API
  slug: open-7digital-playlists-api
- collection_type: open
  name: 7digital Artists Releases API
  slug: open-7digital-releases-api
- collection_type: open
  name: 7digital Artists Sales API
  slug: open-7digital-sales-api
- collection_type: open
  name: 7digital Artists Streaming API
  slug: open-7digital-streaming-api
- collection_type: open
  name: 7digital / MassiveMusic Streaming Platform API
  slug: open-7digital-streaming-platform
- collection_type: open
  name: 7digital Artists Subscriptions API
  slug: open-7digital-subscriptions-api
- collection_type: open
  name: 7digital Artists Tags API
  slug: open-7digital-tags-api
- collection_type: open
  name: 7digital Artists Territories API
  slug: open-7digital-territories-api
- collection_type: open
  name: 7digital Artists Tracks API
  slug: open-7digital-tracks-api
- collection_type: open
  name: 7digital Artists Translations API
  slug: open-7digital-translations-api
- collection_type: open
  name: 7digital Artists User API
  slug: open-7digital-user-api
- collection_type: open
  name: 7digital Artists User Management API
  slug: open-7digital-user-management-api
- collection_type: open
  name: 7digital Artists Users API
  slug: open-7digital-users-api
common:
- group: design
  href: https://artifacts.apis.io/7digital/rules/7digital-rules.yml
  title: ''
  type: Spectral
  url: rules/7digital-rules.yml
- group: design
  href: https://artifacts.apis.io/7digital/rules/7digital-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/7digital-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/7digital/json-ld/7digital-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/7digital-context.jsonld
- group: agent
  href: https://artifacts.apis.io/7digital/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/7digital/asyncapi/7digital-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/7digital-webhooks.yml
- group: design
  href: https://artifacts.apis.io/7digital/data-model/7digital-data-model.yml
  title: ''
  type: DataModel
  url: data-model/7digital-data-model.yml
- group: operate
  href: https://artifacts.apis.io/7digital/changelog/7digital-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/7digital-changelog.yml
- group: design
  href: https://artifacts.apis.io/7digital/errors/7digital-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/7digital-problem-types.yml
- group: design
  href: https://artifacts.apis.io/7digital/conformance/7digital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/7digital-conformance.yml
- group: agent
  href: https://artifacts.apis.io/7digital/llms/7digital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/7digital-llms.txt
- group: agent
  href: https://artifacts.apis.io/7digital/well-known/7digital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/7digital-well-known.yml
- group: other
  href: https://artifacts.apis.io/7digital/hosts/7digital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/7digital-hosts.yml
- group: other
  href: https://artifacts.apis.io/7digital/vendors/7digital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/7digital-vendors.yml
- group: build
  href: https://artifacts.apis.io/7digital/packages/7digital-packages.yml
  title: ''
  type: Packages
  url: packages/7digital-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://uk.7digital.com/signup?return=
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/7digital/7digital-api/issues
- group: commercial
  title: ISC
  type: License
  url: https://github.com/7digital/7digital-api/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/7digital/overview
- group: agent
  href: https://artifacts.apis.io/7digital/agentic-access/7digital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/7digital-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/7digital/security/7digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7digital-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/7digital/authentication/7digital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/7digital-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://uk.7digital.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.massivemusic.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.massivemusic.com/docs/guides-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.massivemusic.com/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.massivemusic.com/changelog
- group: operate
  title: ''
  type: FAQ
  url: https://docs.massivemusic.com/docs/faq
- group: operate
  title: ''
  type: Support
  url: https://docs.massivemusic.com/docs/support
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.massivemusic.com/docs/health-dashboards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.massivemusic.com/docs/sla
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/7digital
- group: build
  title: Node.js Client
  type: GitHubRepository
  url: https://github.com/7digital/7digital-api
- group: build
  title: Python Client
  type: GitHubRepository
  url: https://github.com/7digital/python-7digital-api
- group: build
  title: .NET Wrapper
  type: GitHubRepository
  url: https://github.com/7digital/SevenDigital.Api.Wrapper
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/speeding-water-232919/7digital-client-test-suite/overview
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/7digital/rules/7digital-rules.yml
  title: ''
  type: SpectralRules
  url: rules/7digital-rules.yml
- group: design
  href: https://artifacts.apis.io/7digital/vocabulary/7digital-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/7digital-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/7digital/plans/7digital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7digital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/7digital/rate-limits/7digital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7digital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/7digital/finops/7digital-finops.yml
  title: ''
  type: FinOps
  url: finops/7digital-finops.yml
coverage:
  checked: '2026-12-06'
  detail: 7digital provides music download services and does not expose a public API; attempts to fetch specs from api.7digital.com and developer subdomains returned no contract.
  evidence:
  - status: 200
    url: https://api.7digital.com
  reason: not-a-software-company
  state: none
created: '2026-05-28'
description: 7digital (now operating as MassiveMusic following a corporate pivot toward Songtradr-affiliated business music services) is a B2B music platform that licenses a 100M+ track music catalogue and provides the streaming, download-delivery, royalty-reporting, and content-ingestion infrastructure that powers music services for fitness apps, social-media platforms, background-music providers, interactive-radio products, music stores, and subscription streaming services. The API surface is split into a classic REST API (v1.2) and a modern MassiveMusic Streaming Platform API, both signed with OAuth 1.0 and gated behind a commercial agreement.
examples:
- key_count: 2
  name: Api Artist Details Response Example
  slug: api-artist-details-response-example
- key_count: 6
  name: Api Artist Example
  slug: api-artist-example
- key_count: 5
  name: Api Artist List Response Example
  slug: api-artist-list-response-example
- key_count: 4
  name: Api Basket Example
  slug: api-basket-example
- key_count: 4
  name: Api Basket Item Example
  slug: api-basket-item-example
- key_count: 3
  name: Api Card Registration Example
  slug: api-card-registration-example
- key_count: 5
  name: Api Card Registration Request Example
  slug: api-card-registration-request-example
- key_count: 3
  name: Api Country Example
  slug: api-country-example
- key_count: 6
  name: Api Editorial Item Example
  slug: api-editorial-item-example
- key_count: 2
  name: Api Editorial List Response Example
  slug: api-editorial-list-response-example
- key_count: 2
  name: Api Editorial Response Example
  slug: api-editorial-response-example
- key_count: 6
  name: Api Locker Example
  slug: api-locker-example
- key_count: 6
  name: Api Payment Card Example
  slug: api-payment-card-example
- key_count: 3
  name: Api Price Example
  slug: api-price-example
- key_count: 5
  name: Api Purchase Example
  slug: api-purchase-example
- key_count: 2
  name: Api Release Details Response Example
  slug: api-release-details-response-example
- key_count: 12
  name: Api Release Example
  slug: api-release-example
- key_count: 5
  name: Api Release List Response Example
  slug: api-release-list-response-example
- key_count: 5
  name: Api Subscription Status Example
  slug: api-subscription-status-example
- key_count: 3
  name: Api Tag Example
  slug: api-tag-example
- key_count: 2
  name: Api Tag List Response Example
  slug: api-tag-list-response-example
- key_count: 2
  name: Api Track Details Response Example
  slug: api-track-details-response-example
- key_count: 11
  name: Api Track Example
  slug: api-track-example
- key_count: 5
  name: Api Track List Response Example
  slug: api-track-list-response-example
- key_count: 7
  name: Api User Example
  slug: api-user-example
- key_count: 5
  name: Api User Signup Request Example
  slug: api-user-signup-request-example
- key_count: 4
  name: Api User Update Request Example
  slug: api-user-update-request-example
- key_count: 5
  name: Api Voucher Example
  slug: api-voucher-example
- key_count: 1
  name: Streaming Platform Add Tracks Request Example
  slug: streaming-platform-add-tracks-request-example
- key_count: 5
  name: Streaming Platform Artist Example
  slug: streaming-platform-artist-example
- key_count: 5
  name: Streaming Platform Artist List Response Example
  slug: streaming-platform-artist-list-response-example
- key_count: 2
  name: Streaming Platform Batch Release Request Example
  slug: streaming-platform-batch-release-request-example
- key_count: 3
  name: Streaming Platform Batch Release Response Example
  slug: streaming-platform-batch-release-response-example
- key_count: 2
  name: Streaming Platform Batch Track Request Example
  slug: streaming-platform-batch-track-request-example
- key_count: 3
  name: Streaming Platform Batch Track Response Example
  slug: streaming-platform-batch-track-response-example
- key_count: 4
  name: Streaming Platform Create Playlist Request Example
  slug: streaming-platform-create-playlist-request-example
- key_count: 4
  name: Streaming Platform Create Radio Session Request Example
  slug: streaming-platform-create-radio-session-request-example
- key_count: 5
  name: Streaming Platform Create Subscription Request Example
  slug: streaming-platform-create-subscription-request-example
- key_count: 5
  name: Streaming Platform Create User Request Example
  slug: streaming-platform-create-user-request-example
- key_count: 5
  name: Streaming Platform Credit Item Request Example
  slug: streaming-platform-credit-item-request-example
- key_count: 5
  name: Streaming Platform Device Authorisation Example
  slug: streaming-platform-device-authorisation-example
- key_count: 3
  name: Streaming Platform Device Authorisation Request Example
  slug: streaming-platform-device-authorisation-request-example
- key_count: 2
  name: Streaming Platform Download Url Example
  slug: streaming-platform-download-url-example
- key_count: 6
  name: Streaming Platform Locker Example
  slug: streaming-platform-locker-example
- key_count: 1
  name: Streaming Platform Playback Event Batch Example
  slug: streaming-platform-playback-event-batch-example
- key_count: 4
  name: Streaming Platform Playback Event Example
  slug: streaming-platform-playback-event-example
- key_count: 9
  name: Streaming Platform Playlist Example
  slug: streaming-platform-playlist-example
- key_count: 5
  name: Streaming Platform Playlist List Response Example
  slug: streaming-platform-playlist-list-response-example
- key_count: 6
  name: Streaming Platform Playlist Track Input Example
  slug: streaming-platform-playlist-track-input-example
- key_count: 5
  name: Streaming Platform Radio Session Example
  slug: streaming-platform-radio-session-example
- key_count: 3
  name: Streaming Platform Radio Track Example
  slug: streaming-platform-radio-track-example
- key_count: 3
  name: Streaming Platform Refund Request Example
  slug: streaming-platform-refund-request-example
- key_count: 10
  name: Streaming Platform Release Example
  slug: streaming-platform-release-example
- key_count: 5
  name: Streaming Platform Release List Response Example
  slug: streaming-platform-release-list-response-example
- key_count: 1
  name: Streaming Platform Stream Log Batch Example
  slug: streaming-platform-stream-log-batch-example
- key_count: 6
  name: Streaming Platform Stream Log Example
  slug: streaming-platform-stream-log-example
- key_count: 6
  name: Streaming Platform Subscription Example
  slug: streaming-platform-subscription-example
- key_count: 10
  name: Streaming Platform Track Example
  slug: streaming-platform-track-example
- key_count: 5
  name: Streaming Platform Track List Response Example
  slug: streaming-platform-track-list-response-example
- key_count: 3
  name: Streaming Platform Update Playlist Request Example
  slug: streaming-platform-update-playlist-request-example
- key_count: 3
  name: Streaming Platform Usage Type Example
  slug: streaming-platform-usage-type-example
- key_count: 2
  name: Streaming Platform Usage Type List Response Example
  slug: streaming-platform-usage-type-list-response-example
- key_count: 6
  name: Streaming Platform User Example
  slug: streaming-platform-user-example
features:
- description: Direct licences with major and independent labels. Standard + Enhanced metadata. Pre-cleared Songtradr catalogue (representated catalogue) for synced uses.
  name: 100M+ Track Licensed Catalogue
- description: Free-text search across artists, releases, and tracks; popularity- weighted ranking; alphabetical browse; batch lookup of releases / tracks in a single request.
  name: Catalogue Search + Browse
- description: Preview clips, catalogue streaming, locker streaming, subscription streaming (online + offline), in HLS or HTTP Progressive variants.
  name: HLS and HTTP Progressive Streaming
- description: DMCA and GVL-compliant lean-back radio sessions. Skip-budget and ruleset enforcement on every Get-Next-Track call. Playback events influence subsequent track selection.
  name: Interactive Radio
- description: Subscriber playback gated on a valid subscription record; clientId parameter enforces single-device concurrency.
  name: Subscription Streaming with Device Concurrency
- description: Per-device offline authorisation, encrypted on-device caching, deferred play-event reporting when connectivity is restored.
  name: Offline Mode for Subscriptions
- description: Three logging endpoints (catalogue / preview / subscriber) plus S3-bucket bulk loggers feed Client Usage Reports and Label Reports.
  name: Royalty + Usage Reporting
- description: Log sales in the originating currency, attach purchased content to the user locker, and remove refunds from the sales report.
  name: Sales Credit + Refund Tracking
- description: DDEX ERN message ingestion via SFTP and bulk media transfer for downloading an entire licensed catalogue at 50 req/sec.
  name: Content Delivery (DDEX + SFTP + Media Transfer)
- description: Partner-scoped playlists with optional user association, public / private visibility, descriptions, and per-track source / audioUrl metadata.
  name: Playlist Management API
- description: OAuth 1.0 user accounts with signup, authenticate, and details endpoints. 2-legged (partner) and 3-legged (user-context) flows.
  name: User Account + Authentication
- description: ISO 3166-1 alpha-2 territory codes, IP-to-country resolution for geo-restriction, per-territory pricing in local currency.
  name: Multi-Territory + Multi-Currency
- description: Pre-launch Compliance Testing with Client Success validates that stream logs are correctly attributed to the right usage type before royalty reporting goes live.
  name: Compliance Testing
finops:
- has_sources: true
  method: generated
  name: 7digital Finops
  primary_unit: ''
  service_category: Music Licensing + Streaming Infrastructure
  slug: 7digital-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/7digital.png
integrations:
- description: Documented integration steps for Warner Music Group catalogue + reporting.
  name: Warner Music Group
- description: Security due diligence + integration steps for Universal Music Group.
  name: Universal Music Group
- description: ERN 3.8 message components for catalogue ingestion via SFTP.
  name: DDEX
- description: PayPal Express Checkout integration for basket purchase completion.
  name: PayPal
- description: S3-bucket bulk loggers for stream / preview / subscription logs and bulk batch submission.
  name: AWS S3
- description: Access to the Songtradr pre-cleared catalogue (the represented catalogue) via the same API surface.
  name: Songtradr
- description: Public Postman workspace with example requests covering authentication and core operations.
  name: Postman
json_schemas:
- name: ArtistDetailsResponse
  property_count: 2
  slug: api-artist-details-response
- name: ArtistListResponse
  property_count: 5
  slug: api-artist-list-response
- name: Artist
  property_count: 6
  slug: api-artist
- name: BasketItem
  property_count: 4
  slug: api-basket-item
- name: Basket
  property_count: 4
  slug: api-basket
- name: CardRegistrationRequest
  property_count: 5
  slug: api-card-registration-request
- name: CardRegistration
  property_count: 3
  slug: api-card-registration
- name: Country
  property_count: 3
  slug: api-country
- name: EditorialItem
  property_count: 6
  slug: api-editorial-item
- name: EditorialListResponse
  property_count: 2
  slug: api-editorial-list-response
- name: EditorialResponse
  property_count: 2
  slug: api-editorial-response
- name: Locker
  property_count: 6
  slug: api-locker
- name: PaymentCard
  property_count: 6
  slug: api-payment-card
- name: Price
  property_count: 3
  slug: api-price
- name: Purchase
  property_count: 5
  slug: api-purchase
- name: ReleaseDetailsResponse
  property_count: 2
  slug: api-release-details-response
- name: ReleaseListResponse
  property_count: 5
  slug: api-release-list-response
- name: Release
  property_count: 12
  slug: api-release
- name: SubscriptionStatus
  property_count: 5
  slug: api-subscription-status
- name: TagListResponse
  property_count: 2
  slug: api-tag-list-response
- name: Tag
  property_count: 3
  slug: api-tag
- name: TrackDetailsResponse
  property_count: 2
  slug: api-track-details-response
- name: TrackListResponse
  property_count: 5
  slug: api-track-list-response
- name: Track
  property_count: 11
  slug: api-track
- name: User
  property_count: 7
  slug: api-user
- name: UserSignupRequest
  property_count: 5
  slug: api-user-signup-request
- name: UserUpdateRequest
  property_count: 4
  slug: api-user-update-request
- name: Voucher
  property_count: 5
  slug: api-voucher
- name: AddTracksRequest
  property_count: 1
  slug: streaming-platform-add-tracks-request
- name: ArtistListResponse
  property_count: 5
  slug: streaming-platform-artist-list-response
- name: Artist
  property_count: 5
  slug: streaming-platform-artist
- name: BatchReleaseRequest
  property_count: 2
  slug: streaming-platform-batch-release-request
- name: BatchReleaseResponse
  property_count: 3
  slug: streaming-platform-batch-release-response
- name: BatchTrackRequest
  property_count: 2
  slug: streaming-platform-batch-track-request
- name: BatchTrackResponse
  property_count: 3
  slug: streaming-platform-batch-track-response
- name: CreatePlaylistRequest
  property_count: 4
  slug: streaming-platform-create-playlist-request
- name: CreateRadioSessionRequest
  property_count: 4
  slug: streaming-platform-create-radio-session-request
- name: CreateSubscriptionRequest
  property_count: 5
  slug: streaming-platform-create-subscription-request
- name: CreateUserRequest
  property_count: 5
  slug: streaming-platform-create-user-request
- name: CreditItemRequest
  property_count: 5
  slug: streaming-platform-credit-item-request
- name: DeviceAuthorisationRequest
  property_count: 3
  slug: streaming-platform-device-authorisation-request
- name: DeviceAuthorisation
  property_count: 5
  slug: streaming-platform-device-authorisation
- name: DownloadUrl
  property_count: 2
  slug: streaming-platform-download-url
- name: Locker
  property_count: 6
  slug: streaming-platform-locker
- name: PlaybackEventBatch
  property_count: 1
  slug: streaming-platform-playback-event-batch
- name: PlaybackEvent
  property_count: 4
  slug: streaming-platform-playback-event
- name: PlaylistListResponse
  property_count: 5
  slug: streaming-platform-playlist-list-response
- name: Playlist
  property_count: 9
  slug: streaming-platform-playlist
- name: PlaylistTrackInput
  property_count: 6
  slug: streaming-platform-playlist-track-input
- name: PlaylistTrack
  property_count: 8
  slug: streaming-platform-playlist-track
- name: RadioSession
  property_count: 5
  slug: streaming-platform-radio-session
- name: RadioTrack
  property_count: 3
  slug: streaming-platform-radio-track
- name: RefundRequest
  property_count: 3
  slug: streaming-platform-refund-request
- name: ReleaseListResponse
  property_count: 5
  slug: streaming-platform-release-list-response
- name: Release
  property_count: 10
  slug: streaming-platform-release
- name: StreamLogBatch
  property_count: 1
  slug: streaming-platform-stream-log-batch
- name: StreamLog
  property_count: 6
  slug: streaming-platform-stream-log
- name: Subscription
  property_count: 6
  slug: streaming-platform-subscription
- name: TrackListResponse
  property_count: 5
  slug: streaming-platform-track-list-response
- name: Track
  property_count: 10
  slug: streaming-platform-track
- name: UpdatePlaylistRequest
  property_count: 3
  slug: streaming-platform-update-playlist-request
- name: UsageTypeListResponse
  property_count: 2
  slug: streaming-platform-usage-type-list-response
- name: UsageType
  property_count: 3
  slug: streaming-platform-usage-type
- name: User
  property_count: 6
  slug: streaming-platform-user
json_structures:
- name: Api Artist Details Response Structure
  property_count: 2
  slug: api-artist-details-response-structure
- name: Api Artist List Response Structure
  property_count: 5
  slug: api-artist-list-response-structure
- name: Api Artist Structure
  property_count: 6
  slug: api-artist-structure
- name: Api Basket Item Structure
  property_count: 4
  slug: api-basket-item-structure
- name: Api Basket Structure
  property_count: 4
  slug: api-basket-structure
- name: Api Card Registration Request Structure
  property_count: 5
  slug: api-card-registration-request-structure
- name: Api Card Registration Structure
  property_count: 3
  slug: api-card-registration-structure
- name: Api Country Structure
  property_count: 3
  slug: api-country-structure
- name: Api Editorial Item Structure
  property_count: 6
  slug: api-editorial-item-structure
- name: Api Editorial List Response Structure
  property_count: 2
  slug: api-editorial-list-response-structure
- name: Api Editorial Response Structure
  property_count: 2
  slug: api-editorial-response-structure
- name: Api Locker Structure
  property_count: 6
  slug: api-locker-structure
- name: Api Payment Card Structure
  property_count: 6
  slug: api-payment-card-structure
- name: Api Price Structure
  property_count: 3
  slug: api-price-structure
- name: Api Purchase Structure
  property_count: 5
  slug: api-purchase-structure
- name: Api Release Details Response Structure
  property_count: 2
  slug: api-release-details-response-structure
- name: Api Release List Response Structure
  property_count: 5
  slug: api-release-list-response-structure
- name: Api Release Structure
  property_count: 12
  slug: api-release-structure
- name: Api Subscription Status Structure
  property_count: 5
  slug: api-subscription-status-structure
- name: Api Tag List Response Structure
  property_count: 2
  slug: api-tag-list-response-structure
- name: Api Tag Structure
  property_count: 3
  slug: api-tag-structure
- name: Api Track Details Response Structure
  property_count: 2
  slug: api-track-details-response-structure
- name: Api Track List Response Structure
  property_count: 5
  slug: api-track-list-response-structure
- name: Api Track Structure
  property_count: 11
  slug: api-track-structure
- name: Api User Signup Request Structure
  property_count: 5
  slug: api-user-signup-request-structure
- name: Api User Structure
  property_count: 7
  slug: api-user-structure
- name: Api User Update Request Structure
  property_count: 4
  slug: api-user-update-request-structure
- name: Api Voucher Structure
  property_count: 5
  slug: api-voucher-structure
- name: Streaming Platform Add Tracks Request Structure
  property_count: 1
  slug: streaming-platform-add-tracks-request-structure
- name: Streaming Platform Artist List Response Structure
  property_count: 5
  slug: streaming-platform-artist-list-response-structure
- name: Streaming Platform Artist Structure
  property_count: 5
  slug: streaming-platform-artist-structure
- name: Streaming Platform Batch Release Request Structure
  property_count: 2
  slug: streaming-platform-batch-release-request-structure
- name: Streaming Platform Batch Release Response Structure
  property_count: 3
  slug: streaming-platform-batch-release-response-structure
- name: Streaming Platform Batch Track Request Structure
  property_count: 2
  slug: streaming-platform-batch-track-request-structure
- name: Streaming Platform Batch Track Response Structure
  property_count: 3
  slug: streaming-platform-batch-track-response-structure
- name: Streaming Platform Create Playlist Request Structure
  property_count: 4
  slug: streaming-platform-create-playlist-request-structure
- name: Streaming Platform Create Radio Session Request Structure
  property_count: 4
  slug: streaming-platform-create-radio-session-request-structure
- name: Streaming Platform Create Subscription Request Structure
  property_count: 5
  slug: streaming-platform-create-subscription-request-structure
- name: Streaming Platform Create User Request Structure
  property_count: 5
  slug: streaming-platform-create-user-request-structure
- name: Streaming Platform Credit Item Request Structure
  property_count: 5
  slug: streaming-platform-credit-item-request-structure
- name: Streaming Platform Device Authorisation Request Structure
  property_count: 3
  slug: streaming-platform-device-authorisation-request-structure
- name: Streaming Platform Device Authorisation Structure
  property_count: 5
  slug: streaming-platform-device-authorisation-structure
- name: Streaming Platform Download Url Structure
  property_count: 2
  slug: streaming-platform-download-url-structure
- name: Streaming Platform Locker Structure
  property_count: 6
  slug: streaming-platform-locker-structure
- name: Streaming Platform Playback Event Batch Structure
  property_count: 1
  slug: streaming-platform-playback-event-batch-structure
- name: Streaming Platform Playback Event Structure
  property_count: 4
  slug: streaming-platform-playback-event-structure
- name: Streaming Platform Playlist List Response Structure
  property_count: 5
  slug: streaming-platform-playlist-list-response-structure
- name: Streaming Platform Playlist Structure
  property_count: 9
  slug: streaming-platform-playlist-structure
- name: Streaming Platform Playlist Track Input Structure
  property_count: 6
  slug: streaming-platform-playlist-track-input-structure
- name: Streaming Platform Playlist Track Structure
  property_count: 0
  slug: streaming-platform-playlist-track-structure
- name: Streaming Platform Radio Session Structure
  property_count: 5
  slug: streaming-platform-radio-session-structure
- name: Streaming Platform Radio Track Structure
  property_count: 3
  slug: streaming-platform-radio-track-structure
- name: Streaming Platform Refund Request Structure
  property_count: 3
  slug: streaming-platform-refund-request-structure
- name: Streaming Platform Release List Response Structure
  property_count: 5
  slug: streaming-platform-release-list-response-structure
- name: Streaming Platform Release Structure
  property_count: 10
  slug: streaming-platform-release-structure
- name: Streaming Platform Stream Log Batch Structure
  property_count: 1
  slug: streaming-platform-stream-log-batch-structure
- name: Streaming Platform Stream Log Structure
  property_count: 6
  slug: streaming-platform-stream-log-structure
- name: Streaming Platform Subscription Structure
  property_count: 6
  slug: streaming-platform-subscription-structure
- name: Streaming Platform Track List Response Structure
  property_count: 5
  slug: streaming-platform-track-list-response-structure
- name: Streaming Platform Track Structure
  property_count: 10
  slug: streaming-platform-track-structure
- name: Streaming Platform Update Playlist Request Structure
  property_count: 3
  slug: streaming-platform-update-playlist-request-structure
- name: Streaming Platform Usage Type List Response Structure
  property_count: 2
  slug: streaming-platform-usage-type-list-response-structure
- name: Streaming Platform Usage Type Structure
  property_count: 3
  slug: streaming-platform-usage-type-structure
- name: Streaming Platform User Structure
  property_count: 6
  slug: streaming-platform-user-structure
jsonld:
- class_count: 28
  name: 7Digital Api Context
  property_count: 69
  slug: 7digital-api-context
- class_count: 56
  name: 7Digital Context
  property_count: 100
  slug: 7digital-context
- class_count: 35
  name: 7Digital Streaming Platform Context
  property_count: 75
  slug: 7digital-streaming-platform-context
layout: provider
modified: '2026-05-28'
name: 7digital
nav: Providers
network: true
overview: '7digital is listed with 23 APIs on the [APIs.io](https://apis.io/) network, including Artists API, Basket API, Catalogue API, and 20 more. Tagged areas include Music, Streaming, Licensing, Catalogue, and B2B.


  The 7digital catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 2 Spectral governance rulesets.


  7digital''s developer surface includes changelog, signup flow, authentication, documentation, getting-started guide, API reference, FAQ, and 34 more developer resources.'
plans:
- name: 7digital Plans Pricing
  plan_count: 1
  slug: 7digital-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 7
  name: 7digital Rate Limits
  slug: 7digital-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 7digital — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: 7digital-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: 7digital API Rules
  rule_count: 36
  severity_counts:
    error: 17
    hint: 0
    info: 4
    warn: 15
  slug: 7digital-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: base
      contribution: -4.51
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.91
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.4
    catalog_earned_first_party: 0.0
    catalog_gap: 44.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 36.9
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 0.0
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 25
      marker_coverage: 100.0
      total: 25
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/7digital/7digital-2026-06-20T162807.png
security:
- kind: authentication
  name: 7digital Authentication
  slug: 7digital-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 7digital Domain Security
  slug: 7digital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: 7digital-basket-checkout
  slug: 7digital-basket-checkout
  url: https://artifacts.apis.io/7digital/skills/7digital-basket-checkout.md
- name: 7digital-create-playlist-with-tracks
  slug: 7digital-create-playlist-with-tracks
  url: https://artifacts.apis.io/7digital/skills/7digital-create-playlist-with-tracks.md
- name: 7digital-search-and-fetch-release
  slug: 7digital-search-and-fetch-release
  url: https://artifacts.apis.io/7digital/skills/7digital-search-and-fetch-release.md
- name: 7digital-user-signup-and-authenticate
  slug: 7digital-user-signup-and-authenticate
  url: https://artifacts.apis.io/7digital/skills/7digital-user-signup-and-authenticate.md
slug: 7digital
solutions:
- description: End-to-end recipe for a lean-back retail / hospitality music product.
  name: Background Music Service
- description: End-to-end recipe for a catalogue ingestion + delivery pipeline.
  name: Content Delivery Service
- description: End-to-end recipe for a track / release download storefront.
  name: Download Service
- description: End-to-end recipe for a fitness app with curated music streams.
  name: Fitness Service
- description: End-to-end recipe for a DMCA / GVL-compliant radio station.
  name: Interactive Radio Streaming Service
- description: End-to-end recipe for short-form music with MassiveMusic-managed content delivery.
  name: Social Media Service (Managed)
- description: End-to-end recipe for short-form music with partner-managed content delivery.
  name: Social Media Service (Self-Managed)
- description: End-to-end recipe for a non-subscription catalogue streaming service.
  name: Streaming Service
- description: End-to-end recipe for a subscription-based streaming service with offline mode.
  name: Subscription Streaming Service
tags:
- Music
- Streaming
- Licensing
- Catalogue
- B2B
- Royalty Reporting
- Public APIs
use_cases:
- description: Build a full subscription streaming service on top of licensed catalogue + HLS streaming + subscriber logging.
  name: Music Streaming Service
- description: Stream catalogue tracks to workout sessions, report plays for licensor royalty.
  name: Fitness App with Curated Music
- description: Either MassiveMusic-managed content delivery or self-managed delivery for short-form video music.
  name: Social Media Music
- description: Lean-back music for retail, hospitality, or workplace using catalogue + ruleset-compliant playback.
  name: Background Music Service
- description: Launch a DMCA / GVL-compliant lean-back radio station with skip budgets and playback-event-driven track selection.
  name: Interactive Radio Product
- description: Sell tracks and releases via basket + payment-card + PayPal flows; deliver downloads from the user locker.
  name: Digital Music Storefront
- description: Operate a fully white-labelled subscription music service with offline mode and per-territory licensing.
  name: White-Label Subscription Service
- description: Ingest catalogue via DDEX + SFTP and bulk-download licensed media for upstream distribution.
  name: Content Delivery / Aggregator
website: https://uk.7digital.com
---
