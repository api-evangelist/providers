---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Audiomack Agentic Access
  operation_count: 58
  slug: audiomack-agentic-access
  summary_line: 58 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Artist profiles, uploads, favorites, followers, and pinned items.
  name: Audiomack Artist API
  slug: audiomack-artist-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Aggregate song, album, and playlist charts across timeframes and genres.
  name: Audiomack Chart API
  slug: audiomack-chart-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Songs, albums, streaming, favorites, reposts, and metrics.
  name: Audiomack Music API
  slug: audiomack-music-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Playlist creation, editing, favoriting, and discovery.
  name: Audiomack Playlist API
  slug: audiomack-playlist-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Free-text search and autosuggest across music, albums, and artists.
  name: Audiomack Search API
  slug: audiomack-search-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Tokenised view and play event reporting.
  name: Audiomack Stats API
  slug: audiomack-stats-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: Authenticated user profile, feed, uploads, playlists, and notifications.
  name: Audiomack User API
  slug: audiomack-user-api
- baseURL: https://api.audiomack.com/v1
  baseurl_source: declared
  description: OAuth 1.0a request-token and access-token exchanges.
  name: Audiomack O Auth API
  slug: audiomack-oauth-api
artifact_total: 40
collections:
- collection_type: open
  name: Audiomack Data Artist API
  slug: open-audiomack-artist-api
- collection_type: open
  name: Audiomack Data Artist Chart API
  slug: open-audiomack-chart-api
- collection_type: open
  name: Audiomack Data API
  slug: open-audiomack-data-api
- collection_type: open
  name: Audiomack Data Artist Music API
  slug: open-audiomack-music-api
- collection_type: open
  name: Audiomack Data Artist OAuth API
  slug: open-audiomack-oauth-api
- collection_type: open
  name: Audiomack Data Artist Playlist API
  slug: open-audiomack-playlist-api
- collection_type: open
  name: Audiomack Data Artist Search API
  slug: open-audiomack-search-api
- collection_type: open
  name: Audiomack Data Artist Stats API
  slug: open-audiomack-stats-api
- collection_type: open
  name: Audiomack Data Artist User API
  slug: open-audiomack-user-api
common:
- group: design
  href: https://artifacts.apis.io/audiomack/rules/audiomack-rules.yml
  title: ''
  type: Spectral
  url: rules/audiomack-rules.yml
- group: design
  href: https://artifacts.apis.io/audiomack/vocabulary/audiomack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audiomack-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/audiomack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/audiomack/security/audiomack-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/audiomack-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/audiomack/conformance/audiomack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audiomack-conformance.yml
- group: other
  href: https://artifacts.apis.io/audiomack/hosts/audiomack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audiomack-hosts.yml
- group: build
  href: https://artifacts.apis.io/audiomack/integrations/audiomack-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/audiomack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/audiomack/vendors/audiomack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audiomack-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://audiomack.com/blog
- group: other
  href: https://artifacts.apis.io/audiomack/capabilities/audiomack-capability-edges.yml
  title: Audiomack Business Capability Map
  type: CapabilityMap
  url: capabilities/audiomack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audiomack/agentic-access/audiomack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audiomack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/audiomack/security/audiomack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/audiomack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/audiomack/security/audiomack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiomack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/audiomack/authentication/audiomack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audiomack-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://audiomack.com
- group: start
  title: Audiomack for Creators
  type: Portal
  url: https://creators.audiomack.com
- group: docs
  title: Audiomack Data API Docs
  type: Documentation
  url: https://www.audiomack.com/data-api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.audiomack.com/data-api/docs
- group: build
  title: Audiomack API Examples (PHP)
  type: CodeExamples
  url: https://github.com/audiomack/audiomack-api-examples
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/audiomack
- group: operate
  title: Audiomack Help Center
  type: Support
  url: https://audiomack.zendesk.com/
- group: operate
  title: ''
  type: Contact
  url: https://creators.audiomack.com/contact-us
- group: docs
  title: Legal and DMCA
  type: Documentation
  url: https://creators.audiomack.com/about/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audiomack.com/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audiomack.com/about/privacy-policy
- group: auth
  title: ''
  type: ResponsibleDisclosure
  url: https://creators.audiomack.com/responsible-disclosure
- group: docs
  title: Audiomack Style Guide
  type: Documentation
  url: https://styleguide.audiomack.com
- group: other
  title: Audiomack Studios
  type: Product
  url: https://audiomack.studio
- group: start
  title: ''
  type: Signup
  url: https://audiomack.com/login
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/audiomack
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/audiomack
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/audiomack
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/audiomack
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@audiomack
- group: other
  title: ''
  type: Twitch
  url: https://www.twitch.tv/audiomack
- group: other
  title: Audiomack on Android
  type: Apps
  url: https://play.google.com/store/apps/details?id=com.audiomack
- group: commercial
  href: https://artifacts.apis.io/audiomack/terms/audiomack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audiomack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audiomack/privacy/audiomack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audiomack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audiomack/eligibility/audiomack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audiomack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audiomack/ai-preferences/audiomack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audiomack-ai-preferences.yml
created: '2026-05-25'
description: Audiomack is an on-demand music streaming and audio discovery platform that lets artists and creators upload unlimited music and podcasts and reach listeners through its iOS, Android, and web apps. The service is widely associated with hip-hop, rap, R&B, Afrobeats, dancehall, reggae, electronic, and Latin genres, and is a launchpad for independent and emerging artists worldwide, with particularly strong adoption across Africa, the Caribbean, and the U.S. Audiomack publishes a public Data API at https://api.audiomack.com/v1 that exposes the catalog (songs, albums, playlists), artist profiles and follower graph, search and autosuggest, charts by genre and timeframe, streaming URL issuance, favorites and reposts, ad and view/play stats reporting, and authenticated user resources. Authentication is OAuth 1.0a (three-legged), with an optional unauthenticated `key` parameter for read-only access on some endpoints. Audiomack also publishes a Creators portal, an Artist Guide, Audiomack
  Studios, and the AMP monetization program for artist payouts.
features:
- On-demand music and podcast streaming on iOS, Android, and web
- Unlimited free uploads for artists and creators with no premium creator account
- Public Data API at https://api.audiomack.com/v1 with OAuth 1.0a authentication
- Catalog endpoints for songs, albums, artists, and playlists
- Charts by genre and timeframe (daily, weekly, monthly, yearly, total)
- Full-text search and autosuggest across music, albums, and artists
- Short-lived streaming URL issuance (~10 second TTL) via /music/{id}/play
- Favorites, reposts, follows, pinned items, and activity feeds
- View and play stats reporting via tokenised stats events
- Authenticated user resources: profile, feed, uploads, playlists, favorites, notifications
- AMP (Audiomack Monetization Program) for artist payouts
- Artist Dashboard with consumption analytics
- Hype Machine distribution compatibility
- Strong genre focus on hip-hop, rap, Afrobeats, reggae, dancehall, R&B, electronic, Latin
- React Native open-source components published under the audiomack GitHub org
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/audiomack.png
layout: provider
modified: '2026-10-06'
name: Audiomack
nav: Providers
network: true
overview: 'Audiomack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Artist API, Chart API, Music API, and 5 more. Tagged areas include Music, Music Streaming, Audio, Podcasts, and Hip-Hop.


  The Audiomack catalog on APIs.io includes 1 Spectral governance ruleset.


  Audiomack''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, code examples, support, and 33 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Audiomack API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: audiomack-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.79
  coverage:
    artifact_dirs: 30
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 55.1
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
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
    score: 0.0
screenshot: https://apis.io/screenshots/audiomack/audiomack-2026-06-20T172548.png
security:
- kind: authentication
  name: Audiomack Authentication
  slug: audiomack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Audiomack Domain Security
  slug: audiomack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Audiomack Vulnerability Disclosure
  slug: audiomack-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: audiomack-follow-artist
  slug: audiomack-follow-artist
  url: https://artifacts.apis.io/audiomack/skills/audiomack-follow-artist.md
- name: audiomack-play-music
  slug: audiomack-play-music
  url: https://artifacts.apis.io/audiomack/skills/audiomack-play-music.md
- name: audiomack-stats-record
  slug: audiomack-stats-record
  url: https://artifacts.apis.io/audiomack/skills/audiomack-stats-record.md
slug: audiomack
tags:
- Music
- Music Streaming
- Audio
- Podcasts
- Hip-Hop
- Rap
- Afrobeats
- Reggae
- Dancehall
- R&B
- Electronic
- Charts
- Playlists
- Discovery
- Creator Economy
- Independent Artists
website: https://audiomack.com
---
