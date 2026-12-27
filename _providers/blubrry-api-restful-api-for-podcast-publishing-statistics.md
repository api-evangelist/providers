---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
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
    pagination_ratio: paginated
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Blubrry API Agentic Access
  operation_count: 31
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-agentic-access
  summary_line: 31 operations · 10 acting
api_count: 2
apis:
- description: The Blubrry Podcast Media Hosting API enables uploading and managing podcast media files through third-party applications. Supports listing shows, retrieving unpublished media files, deleting media, a
  name: Blubrry Podcast Media Hosting API
  slug: blubrry-podcast-media-hosting-api
- description: The Blubrry Episode Management API supports creating new podcast episodes (publish, schedule, or save as draft) and updating existing episode fields. Enables CMS and podcast production tools to manage
  name: Blubrry Episode Management API
  slug: blubrry-episode-management-api
- description: The Blubrry Podcast Statistics API provides analytics for podcast episodes including download and play counts, overall show download summaries, monthly download breakdowns, and episode-level statistic
  name: Blubrry Podcast Statistics API
  slug: blubrry-podcast-statistics-api
- description: The Blubrry Podcast Network API provides access to user subscriptions with show management, episode metadata storage including playback status and position, show navigation by category and search, and
  name: Blubrry Podcast Network API
  slug: blubrry-podcast-network-api
- baseURL: https://api.blubrry.com/2
  baseurl_source: declared
  description: Read, create, and update episodes for shows hosted on Blubrry.
  name: Blubrry API Episode API
  phrasing_intents:
  - id: listEpisodes
    intent: List a show's recent episodes
    question: What episodes has my show published recently?
  - id: getEpisode
    intent: Get one episode
    question: How do I look up a single episode by its ID?
  - id: createEpisode
    intent: Publish, schedule or save an episode
    question: How do I publish a new episode for my show?
  - id: updateEpisode
    intent: Edit an existing episode
    question: Can I change the title or summary of an episode I already published?
  - id: updateEpisodeImage
    intent: Set an episode's image
    question: How do I upload a cover image for an episode?
  - id: deleteEpisodeImage
    intent: Remove an episode's image
    question: How do I clear the cover image from an episode?
  - id: getEpisodes
    intent: List episodes with limit and offset
    question: Can I fetch episodes of a show a page at a time with limit and offset?
  phrasing_ops: 7
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-episode-api
- baseURL: https://api.blubrry.com/2
  baseurl_source: declared
  description: Upload and manage media files hosted on Blubrry.
  name: Blubrry API Media API
  phrasing_intents:
  - id: listShows
    intent: List shows I have access to
    question: Which shows does my Blubrry account have access to?
  - id: listShowMedia
    intent: List a show's unpublished media
    question: What unpublished media files does a show have?
  - id: getMedia
    intent: Get a media file's metadata
    question: What metadata is stored for a media file?
  - id: uploadMedia
    intent: Upload or replace a media file
    question: How do I upload a new episode file?
  - id: deleteMedia
    intent: Delete a media file
    question: Can I delete a media file I uploaded?
  - id: migrateAddMedia
    intent: Queue a file for migration into Blubrry hosting
    question: How do I queue an external file for migration into Blubrry?
  - id: migrateRemoveMedia
    intent: Remove a migration request
    question: Can I cancel a queued migration request?
  - id: getMigrationStatus
    intent: Check a show's migration status
    question: Is my show's migration complete?
  phrasing_ops: 11
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-media-api
- baseURL: https://api.blubrry.com/2
  baseurl_source: declared
  description: Podcast download statistics.
  name: Blubrry API Statistics API
  phrasing_intents:
  - id: listStatsShows
    intent: List shows with statistics access
    question: Which of my shows can I pull statistics for?
  - id: getShowStatsSummary
    intent: Get a show's overall download summary
    question: How many downloads has my show had in total?
  - id: getShowEpisodeStats
    intent: Get episode-level downloads for a show
    question: How many downloads did each episode of my show get?
  - id: getShowMonthlyStats
    intent: Break down a show's downloads by month
    question: How have my show's downloads trended month by month?
  - id: getShowCountryStats
    intent: Show a show's downloads by country
    question: Which countries listen to my show most?
  - id: getShowAppTypeStats
    intent: Show a show's downloads by application type
    question: How many of my show's downloads came from mobile apps versus desktop?
  - id: getShowAppStats
    intent: Show a show's downloads by application
    question: Which specific apps have played my show?
  - id: listStatsEpisodes
    intent: List episodes with statistics for a show
    question: Which episodes of my show have statistics available?
  phrasing_ops: 13
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-statistics-api
artifact_total: 23
collections:
- collection_type: open
  name: Blubrry Podcast Hosting & Statistics Episode API
  slug: open-blubrry-api-restful-api-for-podcast-publishing-statistics-episode-api
- collection_type: open
  name: Blubrry Podcast Hosting & Statistics Episode Media API
  slug: open-blubrry-api-restful-api-for-podcast-publishing-statistics-media-api
- collection_type: open
  name: Blubrry Podcast Hosting & Episode Statistics API
  slug: open-blubrry-api-restful-api-for-podcast-publishing-statistics-statistics-api
- collection_type: open
  name: Blubrry Podcast Hosting & Statistics API
  slug: open-blubrry-api-restful-api-for-podcast-publishing-statistics
common:
- group: commercial
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/plans/blubrry-api-restful-api-for-podcast-publishing-statistics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blubrry-api-restful-api-for-podcast-publishing-statistics-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/finops/blubrry-api-restful-api-for-podcast-publishing-statistics-finops.yml
  title: ''
  type: FinOps
  url: finops/blubrry-api-restful-api-for-podcast-publishing-statistics-finops.yml
- group: other
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/capabilities/blubrry-api-restful-api-for-podcast-publishing-statistics-capability-edges.yml
  title: Blubrry API Business Capability Map
  type: CapabilityMap
  url: capabilities/blubrry-api-restful-api-for-podcast-publishing-statistics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/agentic-access/blubrry-api-restful-api-for-podcast-publishing-statistics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blubrry-api-restful-api-for-podcast-publishing-statistics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/security/blubrry-api-restful-api-for-podcast-publishing-statistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blubrry-api-restful-api-for-podcast-publishing-statistics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/authentication/blubrry-api-restful-api-for-podcast-publishing-statistics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blubrry-api-restful-api-for-podcast-publishing-statistics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/scopes/blubrry-api-restful-api-for-podcast-publishing-statistics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blubrry-api-restful-api-for-podcast-publishing-statistics-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blubrry
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rawvoice
- group: company
  title: ''
  type: Website
  url: https://blubrry.com
- group: start
  title: ''
  type: Portal
  url: https://blubrry.com/developer/api/
- group: docs
  title: ''
  type: Documentation
  url: https://blubrry.com/developer/api/
- group: auth
  title: ''
  type: Authentication
  url: https://blubrry.com/developer/api/
- group: build
  title: ''
  type: Integrations
  url: https://blubrry.com/services/partners/
- group: company
  title: ''
  type: Blog
  url: https://blubrry.com/podcast-insider/feed/
- group: docs
  title: ''
  type: APIReference
  url: https://blubrry.com/developer/api/podcaster.html
- group: start
  title: ''
  type: GettingStarted
  url: https://blubrry.com/support/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://blubrry.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://blubrry.com/services/plans-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://blubrry.com/createaccount.php
- group: start
  title: ''
  type: Login
  url: https://blubrry.com/signin.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blubrry.com/about/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blubrry.com/about/privacy-policy/
- group: docs
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/openapi/_original/blubrry-api-restful-api-for-podcast-publishing-statistics-podcaster-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/blubrry-api-restful-api-for-podcast-publishing-statistics-podcaster-openapi.yaml
- group: agent
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/llms/blubrry-api-restful-api-for-podcast-publishing-statistics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blubrry-api-restful-api-for-podcast-publishing-statistics-llms.txt
- group: build
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/packages/blubrry-api-restful-api-for-podcast-publishing-statistics-packages.yml
  title: ''
  type: Packages
  url: packages/blubrry-api-restful-api-for-podcast-publishing-statistics-packages.yml
- group: build
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/packages/blubrry-api-restful-api-for-podcast-publishing-statistics-packages.yml
  title: ''
  type: SDKs
  url: packages/blubrry-api-restful-api-for-podcast-publishing-statistics-packages.yml
- group: design
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/conventions/blubrry-api-restful-api-for-podcast-publishing-statistics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blubrry-api-restful-api-for-podcast-publishing-statistics-conventions.yml
- group: design
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/errors/blubrry-api-restful-api-for-podcast-publishing-statistics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blubrry-api-restful-api-for-podcast-publishing-statistics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/lifecycle/blubrry-api-restful-api-for-podcast-publishing-statistics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blubrry-api-restful-api-for-podcast-publishing-statistics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/conformance/blubrry-api-restful-api-for-podcast-publishing-statistics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blubrry-api-restful-api-for-podcast-publishing-statistics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/conformance/blubrry-api-restful-api-for-podcast-publishing-statistics-conformance.yml
  title: ''
  type: Compliance
  url: conformance/blubrry-api-restful-api-for-podcast-publishing-statistics-conformance.yml
- group: design
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/data-model/blubrry-api-restful-api-for-podcast-publishing-statistics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blubrry-api-restful-api-for-podcast-publishing-statistics-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/rate-limits/blubrry-api-restful-api-for-podcast-publishing-statistics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blubrry-api-restful-api-for-podcast-publishing-statistics-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/mcp/blubrry-api-restful-api-for-podcast-publishing-statistics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/blubrry-api-restful-api-for-podcast-publishing-statistics-mcp.yml
- group: other
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/overlays/blubrry-api-restful-api-for-podcast-publishing-statistics-podcaster-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blubrry-api-restful-api-for-podcast-publishing-statistics-podcaster-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/terms/blubrry-api-restful-api-for-podcast-publishing-statistics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blubrry-api-restful-api-for-podcast-publishing-statistics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/privacy/blubrry-api-restful-api-for-podcast-publishing-statistics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blubrry-api-restful-api-for-podcast-publishing-statistics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/eligibility/blubrry-api-restful-api-for-podcast-publishing-statistics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blubrry-api-restful-api-for-podcast-publishing-statistics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/ai-preferences/blubrry-api-restful-api-for-podcast-publishing-statistics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blubrry-api-restful-api-for-podcast-publishing-statistics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/data-license/blubrry-api-restful-api-for-podcast-publishing-statistics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blubrry-api-restful-api-for-podcast-publishing-statistics-data-license.yml
created: '2025-05-02'
description: Blubrry is a podcast hosting and statistics platform providing a RESTful API for podcast publishing, media management, episode management, audience statistics, and podcast network functionality. The API uses OAuth 2.0 authentication and enables third-party applications to integrate with podcast hosting workflows.
finops:
- has_sources: true
  method: derived
  name: Blubrry API Finops
  primary_unit: subscription
  service_category: ''
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blubrry-api-restful-api-for-podcast-publishing-statistics.png
layout: provider
modified: '2026-09-16'
name: Blubrry API
nav: Providers
network: true
overview: 'Blubrry API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Episode API, Media API, Statistics API, and 4 more. Tagged areas include Podcasts, Audio, Media, Publishing, and Statistics.


  The Blubrry API catalog on APIs.io includes 1 Spectral governance ruleset.


  Blubrry API''s developer surface includes authentication, developer portal, documentation, engineering blog, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Blubrry API Plans Pricing
  plan_count: 9
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-plans-pricing
- name: Blubrry API Price Estimates
  plan_count: 0
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-price-estimates
random_paper: 19
rate_limits:
- limit_count: 0
  name: Blubrry API Rate Limits
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Blubrry API API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 4
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-rules
scopes:
- name: Blubrry API Scopes
  scope_count: 0
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.43
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blubrry-api-restful-api-for-podcast-publishing-statistics/blubrry-api-restful-api-for-podcast-publishing-statistics-2026-06-20T173526.png
security:
- kind: authentication
  name: Blubrry API Authentication
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Blubrry API Domain Security
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: blubrry-audience-report
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-audience-report
  url: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/skills/blubrry-api-restful-api-for-podcast-publishing-statistics-audience-report.md
- name: blubrry-migrate-media
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-migrate-media
  url: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/skills/blubrry-api-restful-api-for-podcast-publishing-statistics-migrate-media.md
- name: blubrry-publish-episode
  slug: blubrry-api-restful-api-for-podcast-publishing-statistics-publish-episode
  url: https://artifacts.apis.io/blubrry-api-restful-api-for-podcast-publishing-statistics/skills/blubrry-api-restful-api-for-podcast-publishing-statistics-publish-episode.md
slug: blubrry-api-restful-api-for-podcast-publishing-statistics
tags:
- Podcasts
- Audio
- Media
- Publishing
- Statistics
website: https://blubrry.com
---
