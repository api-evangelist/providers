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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Podbean Agentic Access
  operation_count: 16
  slug: podbean-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.podbean.com/v1
  baseurl_source: declared
  description: Download, engagement, and advertising reports.
  name: Podbean Analytics API
  phrasing_intents:
  - id: getPodcastDownloadReports
    intent: Get a podcast's download counts
    question: How many downloads did my podcast get over a date range?
  - id: getPodcastEngagementReports
    intent: Get a podcast's engagement data
    question: How engaged are my listeners over a date range?
  - id: getAdvertiseReports
    intent: Get a podcast's ad revenue report
    question: How much ad revenue did my podcast earn over a date range?
  phrasing_ops: 3
  slug: podbean-analytics-api
- baseURL: https://api.podbean.com/v1
  baseurl_source: declared
  description: OAuth 2.0 login dialog, token exchange, inspection, and multi-podcast tokens.
  name: Podbean Authentication API
  phrasing_intents:
  - id: loginDialog
    intent: Start the OAuth login flow
    question: How do I send a user to the Podbean login so my app can manage their podcast?
  - id: getAccessToken
    intent: Exchange an authorization code for an access token
    question: How do I turn the authorization code from the login redirect into an access token?
  - id: debugToken
    intent: Inspect an access token
    question: Which podcast and scopes does a given access token cover?
  - id: getMultiplePodcastsToken
    intent: Get per-podcast tokens for an agency
    question: How do I get one access token for each podcast an agency manages?
  phrasing_ops: 4
  slug: podbean-authentication-api
- baseURL: https://api.podbean.com/v1
  baseurl_source: declared
  description: List, read, publish, update, and delete podcast episodes.
  name: Podbean Episode API
  phrasing_intents:
  - id: listEpisodes
    intent: List a podcast's episodes
    question: What episodes are in my podcast?
  - id: publishEpisode
    intent: Publish a new podcast episode
    question: How do I publish a new episode with a media file?
  - id: getEpisode
    intent: Read a podcast episode
    question: What are the details of one episode?
  - id: updateEpisode
    intent: Update a podcast episode
    question: How do I change the title or content of an existing episode?
  - id: deleteEpisode
    intent: Delete a podcast episode
    question: How do I delete an episode from my podcast?
  phrasing_ops: 5
  slug: podbean-episode-api
- baseURL: https://api.podbean.com/v1
  baseurl_source: declared
  description: Authorize a media/image upload and list uploaded media files.
  name: Podbean File Upload API
  phrasing_intents:
  - id: authorizeFileUpload
    intent: Get a presigned URL to upload a file
    question: How do I upload a new audio file to my podcast episode?
  - id: listMedia
    intent: List previously uploaded media files
    question: Which media files have I uploaded to my podcast?
  phrasing_ops: 2
  slug: podbean-file-upload-api
- baseURL: https://api.podbean.com/v1
  baseurl_source: declared
  description: Read the authorized podcast profile and settings.
  name: Podbean Podcast API
  phrasing_intents:
  - id: getPodcast
    intent: Get my podcast's profile and settings
    question: What are the profile and settings of the podcast my access token belongs to?
  phrasing_ops: 1
  slug: podbean-podcast-api
- baseURL: https://api.podbean.com/v1
  baseurl_source: declared
  description: Embeddable player markup and metadata for a podcast or episode URL.
  name: Podbean o Embed API
  phrasing_intents:
  - id: oembed
    intent: Get embeddable player markup for a podcast
    question: How do I get an embeddable player for a Podbean episode or show?
  phrasing_ops: 1
  slug: podbean-o-embed-api
artifact_total: 30
collections:
- collection_type: open
  name: Podbean Analytics API
  slug: open-podbean-analytics-api
- collection_type: open
  name: Podbean Analytics Authentication API
  slug: open-podbean-authentication-api
- collection_type: open
  name: Podbean Analytics Episode API
  slug: open-podbean-episode-api
- collection_type: open
  name: Podbean Analytics File Upload API
  slug: open-podbean-file-upload-api
- collection_type: open
  name: Podbean Analytics oEmbed API
  slug: open-podbean-oembed-api
- collection_type: open
  name: Podbean Analytics Podcast API
  slug: open-podbean-podcast-api
- collection_type: open
  name: Podbean API
  slug: open-podbean
common:
- group: agent
  href: https://artifacts.apis.io/podbean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/podbean/conventions/podbean-conventions.yml
  title: ''
  type: Conventions
  url: conventions/podbean-conventions.yml
- group: design
  href: https://artifacts.apis.io/podbean/rules/podbean-rules.yml
  title: ''
  type: Spectral
  url: rules/podbean-rules.yml
- group: design
  href: https://artifacts.apis.io/podbean/json-ld/podbean-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/podbean-context.jsonld
- group: design
  href: https://artifacts.apis.io/podbean/vocabulary/podbean-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/podbean-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/podbean/data-model/podbean-data-model.yml
  title: ''
  type: DataModel
  url: data-model/podbean-data-model.yml
- group: design
  href: https://artifacts.apis.io/podbean/errors/podbean-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/podbean-problem-types.yml
- group: design
  href: https://artifacts.apis.io/podbean/conformance/podbean-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podbean-conformance.yml
- group: other
  href: https://artifacts.apis.io/podbean/overlays/podbean-analytics-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podbean-analytics-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/podbean/mcp/podbean-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/podbean-mcp.yml
- group: agent
  href: https://artifacts.apis.io/podbean/well-known/podbean-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podbean-well-known.yml
- group: other
  href: https://artifacts.apis.io/podbean/hosts/podbean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podbean-hosts.yml
- group: build
  href: https://artifacts.apis.io/podbean/integrations/podbean-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/podbean-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/podbean/vendors/podbean-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podbean-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.podbean.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.podbean.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.podbean.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.podbean.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.podbean.com/support/solutions/articles/25000004782-quick-start-guide
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.podbean.com/feed/
- group: other
  href: https://artifacts.apis.io/podbean/capabilities/podbean-capability-edges.yml
  title: Podbean Business Capability Map
  type: CapabilityMap
  url: capabilities/podbean-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/podbean/agentic-access/podbean-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podbean-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/podbean/security/podbean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podbean-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/podbean/authentication/podbean-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podbean-authentication.yml
- group: auth
  href: https://artifacts.apis.io/podbean/scopes/podbean-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/podbean-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/podbean
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podbean
- group: company
  title: ''
  type: Website
  url: https://www.podbean.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.podbean.com/podbean-api-docs/
- group: commercial
  href: https://artifacts.apis.io/podbean/plans/podbean-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podbean-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podbean/rate-limits/podbean-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podbean-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podbean/finops/podbean-finops.yml
  title: ''
  type: FinOps
  url: finops/podbean-finops.yml
- group: start
  title: ''
  type: SignUp
  url: https://developers.podbean.com/
- group: company
  title: ''
  type: Blog
  url: https://www.podbean.com/podcast-news
created: '2026-07-05'
description: Podbean is a podcast hosting, distribution, and monetization platform for creators, businesses, and networks. Its public REST API (base https://api.podbean.com/v1) uses OAuth 2.0 and lets third-party apps and integrations manage a user's podcast programmatically - read podcast profiles, list and publish/update/delete episodes, authorize media file uploads, embed players via oEmbed, and pull download, engagement, and advertising analytics reports. Apps can act on behalf of a single podcast (Client Credentials) or across many podcasts (Multiple Podcasts tokens) for agencies and networks.
finops:
- has_sources: true
  method: generated
  name: Podbean Finops
  primary_unit: ''
  service_category: Media and Content Hosting
  slug: podbean-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podbean.png
json_schemas:
- name: AccessToken
  property_count: 5
  slug: podbean-access-token
- name: EpisodeInput
  property_count: 10
  slug: podbean-episode-input
- name: Episode
  property_count: 13
  slug: podbean-episode
- name: OEmbed
  property_count: 9
  slug: podbean-oembed
- name: Podcast
  property_count: 8
  slug: podbean-podcast
jsonld:
- class_count: 6
  name: Podbean Context
  property_count: 36
  slug: podbean-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.podbean.com over HTTP.
  name: Podbean MCP Server
  slug: podbean
modified: '2026-10-06'
name: Podbean
nav: Providers
network: true
overview: 'Podbean publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Authentication API, Episode API, and 3 more. Tagged areas include Podcasts, Podcast Hosting, Media, Audio, and Episodes.


  The Podbean catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Podbean''s developer surface includes support, getting-started guide, authentication, documentation, signup flow, engineering blog, and 28 more developer resources.'
plans:
- name: Podbean Plans Pricing
  plan_count: 5
  slug: podbean-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Podbean Rate Limits
  slug: podbean-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Podbean API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: podbean-rules
scopes:
- name: Podbean Scopes
  scope_count: 3
  slug: podbean-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.39
  coverage:
    artifact_dirs: 33
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 58.7
    discoverability: 70.0
    operational_transparency: 11.9
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/podbean/podbean-2026-08-17T081313.png
security:
- kind: authentication
  name: Podbean Authentication
  slug: podbean-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Podbean Domain Security
  slug: podbean-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: podbean-authentication-flow
  slug: podbean-authentication-flow
  url: https://artifacts.apis.io/podbean/skills/podbean-authentication-flow.md
- name: podbean-publish-and-list-episodes
  slug: podbean-publish-and-list-episodes
  url: https://artifacts.apis.io/podbean/skills/podbean-publish-and-list-episodes.md
slug: podbean
tags:
- Podcasts
- Podcast Hosting
- Media
- Audio
- Episodes
- Analytics
- Monetization
website: https://www.podbean.com
---
