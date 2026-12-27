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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: creatordb-app Agentic Access
  operation_count: 42
  slug: creatordb-app-agentic-access
  summary_line: 42 operations · 4 acting
api_count: 1
apis:
- baseURL: https://apiv3.creatordb.app
  baseurl_source: declared
  description: The AI Search API from creatordb-app — 1 operation(s) for ai search.
  name: creatordb-app AI Search API
  phrasing_intents:
  - id: getNLS
    intent: Find creators by natural language description
    question: How do I find TikTok or YouTube creators matching a description?
  phrasing_ops: 1
  slug: creatordb-app-ai-search-api
- baseURL: https://apiv3.creatordb.app
  baseurl_source: declared
  description: The General Operations API from creatordb-app — 1 operation(s) for general operations.
  name: creatordb-app General Operations API
  phrasing_intents:
  - id: getApiUsage
    intent: Get API usage statistics
    question: How many API calls have I used this week?
  phrasing_ops: 1
  slug: creatordb-app-general-operations-api
- baseURL: https://apiv3.creatordb.app
  baseurl_source: declared
  description: Instagram creator data endpoints with metrics and advanced search capabilities.
  name: creatordb-app Instagram API
  phrasing_intents:
  - id: searchInstagram
    intent: Search Instagram creators
    question: How do I find Instagram creators with a certain number of followers?
  - id: postInstagramSubmitCreators
    intent: Submit Instagram creators for indexing
    question: How do I add new Instagram creators to the database for indexing?
  - id: getInstagramProfile
    intent: Get an Instagram creator's profile
    question: What are the follower count and account type of an Instagram creator?
  - id: getInstagramContact
    intent: Get an Instagram creator's contact info
    question: How do I get the email contact for an Instagram creator?
  - id: getInstagramPerformance
    intent: Get an Instagram creator's performance
    question: How engaged are an Instagram creator's followers?
  - id: getInstagramPerformanceHistory
    intent: Get an Instagram creator's daily performance history
    question: How has an Instagram creator's follower count changed day by day?
  - id: getInstagramAudience
    intent: Get an Instagram creator's audience demographics
    question: What countries and age groups make up an Instagram creator's audience?
  - id: getInstagramContentDetail
    intent: Get an Instagram creator's latest posts and reels
    question: What are the most recent image posts and reels of an Instagram creator?
  phrasing_ops: 10
  slug: creatordb-app-instagram-api
- baseURL: https://apiv3.creatordb.app
  baseurl_source: declared
  description: Sponsor analysis endpoints including sponsor search and sponsor reports.
  name: creatordb-app Sponsor API
  phrasing_intents:
  - id: searchSponsor
    intent: Search the sponsor database
    question: Which brands are in the sponsor database?
  - id: submitSponsor
    intent: Submit a brand for review
    question: How do I add a brand to the sponsor database?
  - id: getSponsorInformation
    intent: Get a brand's identity and metadata
    question: What industries and key people does a brand have?
  - id: getSponsorList
    intent: List brands in the sponsor directory
    question: What brands are in the sponsor directory?
  - id: getSponsorCreators
    intent: List creators a brand sponsors
    question: Which creators does a brand sponsor on YouTube?
  - id: getSponsorPerformance
    intent: Get sponsored creator performance
    question: How do my sponsored creators perform compared to their overall content?
  - id: getSponsorAudience
    intent: Get sponsored creators' audience demographics
    question: What are the audience demographics of a brand's sponsored creators?
  - id: getSponsorSummary
    intent: Get a brand's summary
    question: What is the total spend and CPM for a brand?
  phrasing_ops: 8
  slug: creatordb-app-sponsor-api
- baseURL: https://apiv3.creatordb.app
  baseurl_source: declared
  description: TikTok creator data endpoints with metrics and advanced search functionality.
  name: creatordb-app Tik Tok API
  phrasing_intents:
  - id: searchTiktok
    intent: Search TikTok creators
    question: How do I find TikTok creators with a certain number of followers?
  - id: submitTiktokCreators
    intent: Submit TikTok creators for indexing
    question: How do I add new TikTok creators to the database for indexing?
  - id: getTiktokProfile
    intent: Get a TikTok creator's profile
    question: How do I get a TikTok creator's profile, statistics and hashtags?
  - id: getTiktokContact
    intent: Get a TikTok creator's contact info
    question: How do I get the email contact for a TikTok creator?
  - id: getTiktokPerformance
    intent: Get a TikTok creator's performance
    question: How do I see a TikTok creator's follower growth and engagement metrics?
  - id: getTiktokPerformanceHistory
    intent: Get a TikTok creator's daily performance history
    question: How do I see a TikTok creator's daily follower growth and engagement over the last 30 days?
  - id: getTiktokAudience
    intent: Get a TikTok creator's audience demographics
    question: How do I see which countries and age groups a TikTok creator's audience comes from?
  - id: getTiktokContentDetail
    intent: Get a TikTok creator's recent videos
    question: How do I see the most recent videos a TikTok creator posted, with engagement metrics?
  phrasing_ops: 9
  slug: creatordb-app-tiktok-api
- baseURL: https://apiv3.creatordb.app
  baseurl_source: declared
  description: YouTube creator data endpoints including basic metrics, historical data, and detailed analytics.
  name: creatordb-app YouTube API
  phrasing_intents:
  - id: searchYoutube
    intent: Search YouTube creators by filters
    question: How do I find YouTube creators with a certain subscriber count or video performance?
  - id: submitYoutubeCreators
    intent: Submit YouTube creators for indexing
    question: How do I add a new YouTube channel to the CreatorDB database?
  - id: getYoutubeProfile
    intent: Get a YouTube creator's profile
    question: What subscriber count and account type does a YouTube creator have?
  - id: getYoutubeContact
    intent: Get a YouTube creator's contact info
    question: How do I get the email contact of a YouTube creator?
  - id: getYoutubePerformance
    intent: Get a YouTube creator's performance metrics
    question: How has a YouTube creator's subscriber count changed over time?
  - id: getYoutubePerformanceHistory
    intent: Get daily performance snapshots for a creator
    question: Can I see a YouTube creator's daily upload and subscriber activity over the past 30 days?
  - id: getYoutubeAudience
    intent: Get a YouTube creator's audience demographics
    question: What country and age group make up a YouTube creator's audience?
  - id: getYoutubeContentDetail
    intent: Get a YouTube creator's recent videos and shorts
    question: What are the most recent videos and shorts of a YouTube creator?
  phrasing_ops: 13
  slug: creatordb-app-youtube-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/creatordb-app/agentic-access/creatordb-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creatordb-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/creatordb-app/rate-limits/creatordb-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatordb-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creatordb-app/plans/creatordb-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatordb-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creatordb-app/rules/creatordb-app-rules.yml
  title: ''
  type: Spectral
  url: rules/creatordb-app-rules.yml
- group: design
  href: https://artifacts.apis.io/creatordb-app/json-ld/creatordb-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creatordb-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/creatordb-app/vocabulary/creatordb-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creatordb-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creatordb-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creatordb-app/data-model/creatordb-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creatordb-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/creatordb-app/changelog/creatordb-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/creatordb-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/creatordb-app/conventions/creatordb-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creatordb-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/creatordb-app/authentication/creatordb-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatordb-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/creatordb-app/errors/creatordb-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creatordb-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creatordb-app/conformance/creatordb-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creatordb-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creatordb-app/llms/creatordb-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creatordb-app-llms.txt
- group: other
  href: https://artifacts.apis.io/creatordb-app/a2a/creatordb-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/creatordb-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/creatordb-app/mcp/creatordb-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/creatordb-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/creatordb-app/mcp/creatordb-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creatordb-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creatordb-app/well-known/creatordb-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creatordb-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/creatordb-app/hosts/creatordb-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creatordb-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/creatordb-app/vendors/creatordb-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creatordb-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/creatordb-app/packages/creatordb-app-packages.yml
  title: ''
  type: SDKs
  url: packages/creatordb-app-packages.yml
- group: build
  href: https://artifacts.apis.io/creatordb-app/packages/creatordb-app-packages.yml
  title: ''
  type: Packages
  url: packages/creatordb-app-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://creatordb.app/free-tools/whats-trending-on-youtube/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.creatordb.app/api-v3/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CreatorDB
- group: auth
  href: https://artifacts.apis.io/creatordb-app/security/creatordb-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatordb-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creatordb.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.creatordb.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.creatordb.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.creatordb.app/api-v3/introduction
- group: operate
  title: ''
  type: Support
  url: mailto:product@creatordb.app
- group: company
  title: ''
  type: Blog
  url: https://creatordb.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://creatordb.app/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creatordb.app/privacy-policy/
- group: other
  href: https://artifacts.apis.io/creatordb-app/privacy/creatordb-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creatordb-app-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.creatordb.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.creatordb.app/.well-known/skills/index.json
created: '2026-10-30'
description: CreatorDB provides a global creator data API and influencer marketing platform, offering real-time analytics on over 30 million YouTube, Instagram, and TikTok profiles. Founded in 2021, the service focuses on Asian markets with deep coverage, delivering proprietary engagement metrics, audience demographics, fake-follower detection, sponsorship history, and time-series data to brands and agencies worldwide.
finops:
- has_sources: true
  method: derived
  name: creatordb-app Finops
  primary_unit: ''
  service_category: ''
  slug: creatordb-app-finops
  template: true
image: https://creatordb.app/logo.png
json_schemas:
- name: InstagramPerformanceData
  property_count: 6
  slug: creatordb-app-instagram-performance-data
- name: InstagramPerformanceHistoryData
  property_count: 1
  slug: creatordb-app-instagram-performance-history-data
- name: InstagramSponsorshipData
  property_count: 1
  slug: creatordb-app-instagram-sponsorship-data
- name: TiktokAudienceData
  property_count: 4
  slug: creatordb-app-tiktok-audience-data
- name: TiktokContactData
  property_count: 1
  slug: creatordb-app-tiktok-contact-data
- name: TiktokContentDetailData
  property_count: 1
  slug: creatordb-app-tiktok-content-detail-data
- name: TiktokPerformanceData
  property_count: 4
  slug: creatordb-app-tiktok-performance-data
- name: TiktokPerformanceHistoryData
  property_count: 1
  slug: creatordb-app-tiktok-performance-history-data
- name: TiktokProfileData
  property_count: 22
  slug: creatordb-app-tiktok-profile-data
- name: YoutubePerformanceData
  property_count: 10
  slug: creatordb-app-youtube-performance-data
- name: YoutubePerformanceHistoryData
  property_count: 1
  slug: creatordb-app-youtube-performance-history-data
- name: YoutubeSponsorshipData
  property_count: 1
  slug: creatordb-app-youtube-sponsorship-data
jsonld:
- class_count: 21
  name: Creatordb App Context
  property_count: 57
  slug: creatordb-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.creatordb.app.
  name: creatordb-app MCP Server
  slug: creatordb-app-mcp-yml
modified: '2026-10-30'
name: creatordb-app
nav: Providers
network: true
overview: 'creatordb-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI Search API, General Operations API, Instagram API, and 3 more. Tagged areas include Company, Creator Data, Influencer Marketing, Analytics, and Asia.


  The creatordb-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  creatordb-app''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: creatordb-app Plans Pricing
  plan_count: 4
  slug: creatordb-app-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: creatordb-app Rate Limits
  slug: creatordb-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: creatordb-app API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: creatordb-app-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.38
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 59.8
    discoverability: 76.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/creatordb-app/creatordb-app-2026-11-03T125541.png
security:
- kind: authentication
  name: creatordb-app Authentication
  slug: creatordb-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: creatordb-app Domain Security
  slug: creatordb-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: account
  slug: creatordb-app-account
  url: https://artifacts.apis.io/creatordb-app/skills/creatordb-app-account.md
- name: brand-sponsorship
  slug: creatordb-app-brand-sponsorship
  url: https://artifacts.apis.io/creatordb-app/skills/creatordb-app-brand-sponsorship.md
- name: content-analysis
  slug: creatordb-app-content-analysis
  url: https://artifacts.apis.io/creatordb-app/skills/creatordb-app-content-analysis.md
- name: creator-csv-workflow
  slug: creatordb-app-creator-csv-workflow
  url: https://artifacts.apis.io/creatordb-app/skills/creatordb-app-creator-csv-workflow.md
- name: creator-enrichment
  slug: creatordb-app-creator-enrichment
  url: https://artifacts.apis.io/creatordb-app/skills/creatordb-app-creator-enrichment.md
- name: creator-search
  slug: creatordb-app-creator-search
  url: https://artifacts.apis.io/creatordb-app/skills/creatordb-app-creator-search.md
slug: creatordb-app
tags:
- Company
- Creator Data
- Influencer Marketing
- Analytics
- Asia
website: https://creatordb.app/
---
