---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ShortVid API Agentic Access
  operation_count: 26
  slug: shortvidapi-com-agentic-access
  summary_line: 26 operations
api_count: 1
apis:
- description: Official remote Model Context Protocol server exposing the ShortVid API data endpoints as read-only agent tools over Streamable HTTP, with an API-key endpoint for Claude Code and Cursor and an OAuth 2
  name: ShortVid API MCP Server
  slug: shortvid-mcp
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Top-level video comments and nested second-level replies.
  name: ShortVid API Comments API
  slug: shortvidapi-com-comments-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: TikTok Creative Center top ads library and 1080p ad creative details.
  name: ShortVid API Commercial Ads API
  slug: shortvidapi-com-commercial-ads-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Link-in-Bio storefront parsing (Linktree, Beacons, Stan, Bio.site) and SSRF-protected shortlink / affiliate redirect unwrapping.
  name: ShortVid API Creator Monetization API
  slug: shortvidapi-com-creator-monetization-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Creator followers and following lists (up to 200 per call).
  name: ShortVid API Followers API
  slug: shortvidapi-com-followers-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Hashtag challenge metrics and tagged video feeds.
  name: ShortVid API Hashtags API
  slug: shortvidapi-com-hashtags-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Instagram creator/brand profiles, Reels feeds, post/carousel MP4 details, and comments.
  name: ShortVid API Instagram API
  slug: shortvidapi-com-instagram-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Facebook & Instagram Ad Library commercial creative search.
  name: ShortVid API Meta / Facebook Ads API
  slug: shortvidapi-com-meta-facebook-ads-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Sound/music track details and videos using a sound.
  name: ShortVid API Music API
  slug: shortvidapi-com-music-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Regional trending video feeds by country code.
  name: ShortVid API Trending API
  slug: shortvidapi-com-trending-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Creator profile info, public video posts, and creator search.
  name: ShortVid API Users API
  slug: shortvidapi-com-users-api
- baseURL: https://api.shortvidapi.com
  baseurl_source: declared
  description: Single video structured video metadata & media stream parser & keyword video search.
  name: ShortVid API Videos API
  slug: shortvidapi-com-videos-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/shortvidapi-com/agentic-access/shortvidapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shortvidapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shortvidapi-com/rate-limits/shortvidapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shortvidapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shortvidapi-com/plans/shortvidapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortvidapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/rules/shortvidapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shortvidapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/json-ld/shortvidapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shortvidapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/vocabulary/shortvidapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shortvidapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shortvidapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/data-model/shortvidapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shortvidapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/conventions/shortvidapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shortvidapi-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/shortvidapi-com/sandbox/shortvidapi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shortvidapi-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/shortvidapi-com/scopes/shortvidapi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shortvidapi-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/lifecycle/shortvidapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shortvidapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/errors/shortvidapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shortvidapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shortvidapi-com/conformance/shortvidapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortvidapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shortvidapi-com/llms/shortvidapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shortvidapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shortvidapi-com/a2a/shortvidapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shortvidapi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/shortvidapi-com/mcp/shortvidapi-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shortvidapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shortvidapi-com/well-known/shortvidapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shortvidapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shortvidapi-com/hosts/shortvidapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shortvidapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/shortvidapi-com/integrations/shortvidapi-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shortvidapi-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shortvidapi-com/vendors/shortvidapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shortvidapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/shortvidapi-com/packages/shortvidapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/shortvidapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/shortvidapi-com/packages/shortvidapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/shortvidapi-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/shortvidapi-com/authentication/shortvidapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shortvidapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shortvidapi-com/security/shortvidapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortvidapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shortvidapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shortvidapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://shortvidapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://shortvidapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://shortvidapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shortvidapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shortvidapi.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://shortvidapi.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shortvidapi
- group: start
  title: ''
  type: GettingStarted
  url: https://shortvidapi.com/docs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shortvidapi.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://shortvidapi.com/privacy
created: '2026-12-23'
description: 'ShortVid API (shortvidapi.com) is a commercial real-time data API for public short-form video: TikTok videos, creators, followers, comments, hashtags, sounds, trending feeds and Creative Center ads, plus Instagram Reels and profiles and the Meta (Facebook and Instagram) Ad Library. It is read-only and served as a REST API with an OpenAPI 3.0 description, a remote Streamable HTTP MCP server (API-key and OAuth 2.1 variants) and a local stdio MCP script. Access is either a tk_ API key on a unified credit system ($1 = 10,000 credits) or zero-signup x402 pay-per-call micropayments in Base Mainnet USDC.'
image: https://shortvidapi.com/logo-512.png
jsonld:
- class_count: 1
  name: Shortvidapi Com Context
  property_count: 3
  slug: shortvidapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.shortvidapi.com requiring an API key; 25 tools listed.
  name: ShortVid API MCP Server
  slug: shortvid-api-mcp-server
modified: '2026-12-23'
name: ShortVid API
nav: Providers
network: true
overview: 'ShortVid API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Comments API, Commercial Ads API, Creator Monetization API, and 9 more. Tagged areas include Company, TikTok, Instagram, Short-Form Video, and Social Media Data.


  The ShortVid API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShortVid API''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, getting-started guide, and 31 more developer resources.'
plans:
- name: ShortVid API Plans Pricing
  plan_count: 6
  slug: shortvidapi-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: ShortVid API Rate Limits
  slug: shortvidapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ShortVid API API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: shortvidapi-com-rules
scopes:
- name: ShortVid API Scopes
  scope_count: 1
  slug: shortvidapi-com-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 58.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.69
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 67.4
    developer_ergonomics: 48.3
    discoverability: 91.7
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: ShortVid API Authentication
  slug: shortvidapi-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ShortVid API Domain Security
  slug: shortvidapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: ad-intelligence
  slug: shortvidapi-com-ad-intelligence
  url: https://artifacts.apis.io/shortvidapi-com/skills/shortvidapi-com-ad-intelligence.md
- name: creator-profile-analysis
  slug: shortvidapi-com-creator-profile-analysis
  url: https://artifacts.apis.io/shortvidapi-com/skills/shortvidapi-com-creator-profile-analysis.md
- name: instagram-reels-research
  slug: shortvidapi-com-instagram-reels-research
  url: https://artifacts.apis.io/shortvidapi-com/skills/shortvidapi-com-instagram-reels-research.md
- name: shortvidapi
  slug: shortvidapi-com-provider-skill
  url: https://artifacts.apis.io/shortvidapi-com/skills/shortvidapi-com-provider-skill.md
- name: video-and-comment-research
  slug: shortvidapi-com-video-and-comment-research
  url: https://artifacts.apis.io/shortvidapi-com/skills/shortvidapi-com-video-and-comment-research.md
slug: shortvidapi-com
tags:
- Company
- TikTok
- Instagram
- Short-Form Video
- Social Media Data
- Ad Intelligence
- MCP
- x402
- Creator Economy
website: https://shortvidapi.com/
---
