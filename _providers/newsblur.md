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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  description: Login, logout and signup.
  name: NewsBlur Authentication API
  slug: newsblur-authentication-api
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  conformant_ops: 0
  description: Intelligence training classifiers.
  name: NewsBlur Classifiers API
  slug: newsblur-classifiers-api
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  description: Subscriptions, folders and organization.
  name: NewsBlur Feed Management API
  slug: newsblur-feed-management-api
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  conformant_ops: 0
  description: Feed subscription, search and metadata.
  name: NewsBlur Feeds API
  slug: newsblur-feeds-api
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  description: OPML import and export.
  name: NewsBlur Import Export API
  slug: newsblur-import-export-api
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  conformant_ops: 0
  description: Blurblogs, sharing, following and comments.
  name: NewsBlur Social API
  slug: newsblur-social-api
- baseURL: https://www.newsblur.com
  baseurl_source: spec
  conformant_ops: 0
  description: Reading, marking and starring stories.
  name: NewsBlur Stories API
  slug: newsblur-stories-api
artifact_total: 21
collections:
- collection_type: open
  name: NewsBlur authentication API
  slug: open-newsblur-authentication-api
- collection_type: open
  name: NewsBlur authentication classifiers API
  slug: open-newsblur-classifiers-api
- collection_type: open
  name: NewsBlur authentication feed-management API
  slug: open-newsblur-feed-management-api
- collection_type: open
  name: NewsBlur authentication feeds API
  slug: open-newsblur-feeds-api
- collection_type: open
  name: NewsBlur authentication import-export API
  slug: open-newsblur-import-export-api
- collection_type: open
  name: NewsBlur authentication social API
  slug: open-newsblur-social-api
- collection_type: open
  name: NewsBlur authentication stories API
  slug: open-newsblur-stories-api
common:
- group: other
  href: https://artifacts.apis.io/newsblur/capabilities/newsblur-capability-edges.yml
  title: NewsBlur Business Capability Map
  type: CapabilityMap
  url: capabilities/newsblur-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.newsblur.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.newsblur.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.newsblur.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.newsblur.com/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/samuelclay/NewsBlur
- group: operate
  title: ''
  type: Support
  url: https://forum.newsblur.com
- group: company
  title: ''
  type: Blog
  url: https://blog.newsblur.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newsblur.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newsblur.com/tos
- group: start
  title: ''
  type: SignUp
  url: https://www.newsblur.com/
- group: agent
  href: https://artifacts.apis.io/newsblur/mcp/newsblur-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/newsblur-mcp.yml
- group: auth
  href: https://artifacts.apis.io/newsblur/authentication/newsblur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newsblur-authentication.yml
- group: design
  href: https://artifacts.apis.io/newsblur/conventions/newsblur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newsblur-conventions.yml
- group: build
  href: https://artifacts.apis.io/newsblur/packages/newsblur-packages.yml
  title: ''
  type: Packages
  url: packages/newsblur-packages.yml
- group: agent
  href: https://artifacts.apis.io/newsblur/llms/newsblur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newsblur-llms.txt
- group: agent
  href: https://artifacts.apis.io/newsblur/well-known/newsblur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newsblur-well-known.yml
- group: design
  href: https://artifacts.apis.io/newsblur/lifecycle/newsblur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/newsblur-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/newsblur/security/newsblur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsblur-domain-security.yml
- group: design
  href: https://artifacts.apis.io/newsblur/data-model/newsblur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/newsblur-data-model.yml
- group: design
  href: https://artifacts.apis.io/newsblur/errors/newsblur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newsblur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/newsblur/conformance/newsblur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newsblur-conformance.yml
- group: other
  href: https://artifacts.apis.io/newsblur/overlays/newsblur-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/newsblur-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/newsblur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/newsblur/terms/newsblur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newsblur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newsblur/privacy/newsblur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newsblur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newsblur/eligibility/newsblur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newsblur-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newsblur/ai-preferences/newsblur-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newsblur-ai-preferences.yml
created: '2026-07-17'
description: NewsBlur is a personal news reader that brings people together to talk about the world. It is an RSS/Atom feed aggregator with training-based intelligence (hide or highlight stories per feed), original-site and original-text views, saved (starred) stories, folders, OPML import/export, and a social layer of shareable "blurblogs" with following, comments and likes. NewsBlur is open source (MIT, github.com/samuelclay/NewsBlur), runs native iOS, macOS and Android apps, and exposes a documented HTTP API plus an official hosted Model Context Protocol (MCP) server at newsblur.com/mcp for AI agents. This profile captures NewsBlur's public API surface for the API Evangelist network.
image: https://www.newsblur.com/media/img/logo_512.png
layout: provider
mcp_servers:
- description: 'NewsBlur ships an official hosted Model Context Protocol (MCP) server that lets AI agents (Claude Desktop, Claude Code, Cursor, or any MCP-compatible client) interact with a user''s feeds, stories and '
  name: NewsBlur MCP Server
  slug: newsblur
modified: '2026-07-20'
name: NewsBlur
nav: Providers
network: true
overview: 'NewsBlur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Classifiers API, Feed Management API, and 4 more. Tagged areas include Company, RSS, News, Feed Reader, and Aggregator.


  The NewsBlur catalog on APIs.io includes 1 Spectral governance ruleset.


  NewsBlur''s developer surface includes documentation, API reference, support, engineering blog, signup flow, authentication, and 22 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: NewsBlur API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: newsblur-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 45.9
    discoverability: 60.0
    operational_transparency: 4.8
  previous_composite: 39.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/newsblur/newsblur-2026-08-07T185129.png
security:
- kind: authentication
  name: NewsBlur Authentication
  slug: newsblur-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NewsBlur Domain Security
  slug: newsblur-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Read and triage your NewsBlur river
  slug: newsblur-read-and-triage
  url: https://artifacts.apis.io/newsblur/skills/newsblur-read-and-triage.md
- name: Save and share a story to your blurblog
  slug: newsblur-save-and-share
  url: https://artifacts.apis.io/newsblur/skills/newsblur-save-and-share.md
- name: Subscribe to a feed and organize it
  slug: newsblur-subscribe-and-organize
  url: https://artifacts.apis.io/newsblur/skills/newsblur-subscribe-and-organize.md
slug: newsblur
tags:
- Company
- RSS
- News
- Feed Reader
- Aggregator
- Social
- Content
- Media
- Open Source
- MCP
website: https://www.newsblur.com/
---
