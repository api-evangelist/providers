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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SocialListeningAPI Agentic Access
  operation_count: 43
  slug: sociallisteningapi-agentic-access
  summary_line: 43 operations
api_count: 1
apis:
- description: Hosted remote MCP server for Claude and ChatGPT that exposes the SocialListeningAPI search tools (all sources except Discourse). Clients connect through OAuth 2.0 (authorization code + PKCE, scopes mc
  name: SocialListeningAPI MCP Server
  slug: sociallisteningapi-mcp
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: Discourse API endpoints.
  name: SocialListeningAPI Discourse API
  slug: sociallisteningapi-discourse-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: Facebook API endpoints.
  name: SocialListeningAPI Facebook API
  slug: sociallisteningapi-facebook-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: Google API endpoints.
  name: SocialListeningAPI Google API
  slug: sociallisteningapi-google-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: Instagram API endpoints.
  name: SocialListeningAPI Instagram API
  slug: sociallisteningapi-instagram-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: API discovery endpoints.
  name: SocialListeningAPI Meta API
  slug: sociallisteningapi-meta-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: Pinterest API endpoints.
  name: SocialListeningAPI Pinterest API
  slug: sociallisteningapi-pinterest-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: Reddit API endpoints.
  name: SocialListeningAPI Reddit API
  slug: sociallisteningapi-reddit-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: TikTok API endpoints.
  name: SocialListeningAPI Tiktok API
  slug: sociallisteningapi-tiktok-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: X API endpoints.
  name: SocialListeningAPI X API
  slug: sociallisteningapi-x-api
- baseURL: https://api.sociallisteningapi.com
  baseurl_source: declared
  description: YouTube API endpoints.
  name: SocialListeningAPI YouTube API
  slug: sociallisteningapi-youtube-api
- baseURL: https://api.sociallisteningapi.com/mcp
  baseurl_source: declared
  description: Hacker News API endpoints.
  name: SocialListeningAPI Hacker News API
  slug: sociallisteningapi-hacker-news-api
- baseURL: https://api.sociallisteningapi.com/mcp
  baseurl_source: declared
  description: LinkedIn API endpoints.
  name: SocialListeningAPI Linked In API
  slug: sociallisteningapi-linked-in-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/sociallisteningapi/capabilities/sociallisteningapi-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sociallisteningapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sociallisteningapi/mcp/sociallisteningapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sociallisteningapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sociallisteningapi/agentic-access/sociallisteningapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sociallisteningapi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sociallisteningapi/rate-limits/sociallisteningapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sociallisteningapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sociallisteningapi/plans/sociallisteningapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sociallisteningapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/rules/sociallisteningapi-rules.yml
  title: ''
  type: Spectral
  url: rules/sociallisteningapi-rules.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/json-ld/sociallisteningapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sociallisteningapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/vocabulary/sociallisteningapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sociallisteningapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sociallisteningapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/data-model/sociallisteningapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sociallisteningapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/conventions/sociallisteningapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sociallisteningapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sociallisteningapi/scopes/sociallisteningapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sociallisteningapi-scopes.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/lifecycle/sociallisteningapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sociallisteningapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/errors/sociallisteningapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sociallisteningapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sociallisteningapi/conformance/sociallisteningapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sociallisteningapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/sociallisteningapi/overlays/sociallisteningapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sociallisteningapi-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sociallisteningapi/llms/sociallisteningapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sociallisteningapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/sociallisteningapi/well-known/sociallisteningapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sociallisteningapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/sociallisteningapi/hosts/sociallisteningapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sociallisteningapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/sociallisteningapi/vendors/sociallisteningapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sociallisteningapi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sociallisteningapi/security/sociallisteningapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sociallisteningapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sociallisteningapi/authentication/sociallisteningapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sociallisteningapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sociallisteningapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sociallisteningapi.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://sociallisteningapi.com/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://sociallisteningapi.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://sociallisteningapi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://sociallisteningapi.com/support
- group: company
  title: ''
  type: Blog
  url: https://sociallisteningapi.com/articles
- group: start
  title: ''
  type: SignUp
  url: https://app.sociallisteningapi.com?type=signup
- group: start
  title: ''
  type: Login
  url: https://app.sociallisteningapi.com?type=login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sociallisteningapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sociallisteningapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/sociallisteningapi/terms/sociallisteningapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sociallisteningapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sociallisteningapi/privacy/sociallisteningapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sociallisteningapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sociallisteningapi/eligibility/sociallisteningapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sociallisteningapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sociallisteningapi/ai-preferences/sociallisteningapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sociallisteningapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sociallisteningapi/data-license/sociallisteningapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sociallisteningapi-data-license.yml
created: '2026-09-23'
description: SocialListeningAPI is a social listening API for developers and AI agents that searches public posts, videos, profiles, forum discussions and Google results across LinkedIn, X, Reddit, Facebook, Hacker News, TikTok, YouTube, Pinterest, Instagram, Google and Discourse through one x-api-key and a normalized response shape. It is priced with one-time credit packs that do not expire, publishes an OpenAPI 3.1 document at api.sociallisteningapi.com/openapi.json, and runs an OAuth-protected remote MCP server for Claude and ChatGPT. It began as the API behind the Mentionkit social listening app and is operated by Nazare Studios Pty Ltd (Victoria, Australia).
finops:
- has_sources: true
  method: derived
  name: SocialListeningAPI Finops
  primary_unit: ''
  service_category: ''
  slug: sociallisteningapi-finops
  template: true
image: https://sociallisteningapi.com/banner.jpg
json_schemas:
- name: CommentSearchResponse
  property_count: 9
  slug: sociallisteningapi-comment-search-response
- name: DiscourseSearchResponse
  property_count: 9
  slug: sociallisteningapi-discourse-search-response
- name: DiscoverySearchResponse
  property_count: 9
  slug: sociallisteningapi-discovery-search-response
- name: GoogleSearchResponse
  property_count: 9
  slug: sociallisteningapi-google-search-response
- name: ProfileResponse
  property_count: 9
  slug: sociallisteningapi-profile-response
- name: SocialSearchResponse
  property_count: 9
  slug: sociallisteningapi-social-search-response
jsonld:
- class_count: 24
  name: Sociallisteningapi Context
  property_count: 58
  slug: sociallisteningapi-context
layout: provider
mcp_servers:
- description: SocialListeningAPI's MCP connects public social search to Claude and ChatGPT. It is listed in Claude's connector directory and connects through OAuth; searches use credits from the approved workspace.
  name: SocialListeningAPI MCP
  slug: sociallisteningapi-mcp
modified: '2026-09-23'
name: SocialListeningAPI
nav: Providers
network: true
overview: 'SocialListeningAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Discourse API, Facebook API, Google API, and 10 more. Tagged areas include Social Listening, Social Media, Search, Brand Monitoring, and Market Research.


  The SocialListeningAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialListeningAPI''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 31 more developer resources.'
plans:
- name: SocialListeningAPI Plans Pricing
  plan_count: 3
  slug: sociallisteningapi-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: SocialListeningAPI Rate Limits
  slug: sociallisteningapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: SocialListeningAPI API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: sociallisteningapi-rules
scopes:
- name: SocialListeningAPI Scopes
  scope_count: 2
  slug: sociallisteningapi-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    base: 58.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.06
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 49.4
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sociallisteningapi/sociallisteningapi-2026-10-11T130041.png
security:
- kind: authentication
  name: SocialListeningAPI Authentication
  slug: sociallisteningapi-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: SocialListeningAPI Domain Security
  slug: sociallisteningapi-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: sociallisteningapi-cross-platform-mention-search
  slug: sociallisteningapi-cross-platform-mention-search
- name: sociallisteningapi-reddit-thread-research
  slug: sociallisteningapi-reddit-thread-research
- name: sociallisteningapi-x-conversation-research
  slug: sociallisteningapi-x-conversation-research
slug: sociallisteningapi
tags:
- Social Listening
- Social Media
- Search
- Brand Monitoring
- Market Research
- MCP
- Reddit
- LinkedIn
website: https://sociallisteningapi.com/
---
