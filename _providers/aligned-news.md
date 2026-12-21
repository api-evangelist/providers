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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Aligned News Agentic Access
  operation_count: 11
  slug: aligned-news-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: Reference Model Context Protocol server distributed as a single TypeScript file (mcp-server.ts) that proxies the Aligned News REST API to MCP-compatible AI tools like Claude Code, Claude Desktop, Curs
  name: Aligned News MCP Server
  slug: aligned-news-mcp-server
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: Curated groupings of related stories around themes.
  name: Aligned News Bundles API
  slug: aligned-news-bundles-api
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: All current stories grouped by section.
  name: Aligned News Feed API
  slug: aligned-news-news-feed-api
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: Trend deep-dives and longer-form analysis.
  name: Aligned News Reports API
  slug: aligned-news-reports-api
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: Full-text search across stories, signals, and reports.
  name: Aligned News Search API
  slug: aligned-news-search-api
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: Topical sections used to organize stories.
  name: Aligned News Sections API
  slug: aligned-news-sections-api
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: Early pattern detections with editorial badges.
  name: Aligned News Signals API
  slug: aligned-news-signals-api
- baseURL: https://alignednews.com/v1
  baseurl_source: declared
  description: AI news stories curated and synthesized from monitored accounts.
  name: Aligned News Stories API
  slug: aligned-news-stories-api
artifact_total: 60
collections:
- collection_type: open
  name: Aligned News REST Bundles API
  slug: open-aligned-news-bundles-api
- collection_type: open
  name: Aligned News REST Bundles News Feed API
  slug: open-aligned-news-news-feed-api
- collection_type: open
  name: Aligned News REST Bundles Reports API
  slug: open-aligned-news-reports-api
- collection_type: open
  name: Aligned News REST Bundles Search API
  slug: open-aligned-news-search-api
- collection_type: open
  name: Aligned News REST Bundles Sections API
  slug: open-aligned-news-sections-api
- collection_type: open
  name: Aligned News REST Bundles Signals API
  slug: open-aligned-news-signals-api
- collection_type: open
  name: Aligned News REST Bundles Stories API
  slug: open-aligned-news-stories-api
- collection_type: open
  name: Aligned News REST API
  slug: open-aligned-news
common:
- group: other
  href: https://artifacts.apis.io/aligned-news/capabilities/aligned-news-capability-edges.yml
  title: Aligned News Business Capability Map
  type: CapabilityMap
  url: capabilities/aligned-news-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/aligned-news/plans/aligned-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aligned-news-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aligned-news/rate-limits/aligned-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aligned-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aligned-news/finops/aligned-news-finops.yml
  title: ''
  type: FinOps
  url: finops/aligned-news-finops.yml
- group: agent
  href: https://artifacts.apis.io/aligned-news/agentic-access/aligned-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aligned-news-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aligned-news/security/aligned-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aligned-news-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aligned-news/authentication/aligned-news-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aligned-news-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://alignednews.com/
- group: other
  title: ''
  type: How It Works
  url: https://alignednews.com/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://alignednews.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://alignednews.com/pricing
- group: other
  title: ''
  type: Developers
  url: https://alignednews.com/developers
- group: start
  title: ''
  type: Signup
  url: https://alignednews.com/account
- group: other
  title: ''
  type: Sitemap
  url: https://alignednews.com/sitemap.xml
- group: other
  title: ''
  type: Robots TXT
  url: https://alignednews.com/robots.txt
- group: other
  title: ''
  type: Research
  url: https://alignednews.com/research
- group: other
  title: ''
  type: Signals
  url: https://alignednews.com/signals
- group: other
  title: ''
  type: Reports
  url: https://alignednews.com/reports
- group: other
  title: ''
  type: Bundles
  url: https://alignednews.com/bundles
- group: other
  title: ''
  type: AI
  url: https://alignednews.com/ai
- group: agent
  title: ''
  type: MCP Server
  url: https://alignednews.com/mcp-server.ts
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Aligned-news
- group: company
  title: ''
  type: Blog
  url: https://alignednews.com/feed
created: '2026-05-06'
description: Aligned News is an AI-native intelligence and news platform that synthesizes AI-powered briefings from 63 curated X lists tracking 100,000+ accounts in AI, tech, and science, and publishes Stories, Signals, Reports, and Bundles via web, REST API, and a downloadable MCP server for AI tools like Claude, Cursor, and Windsurf.
examples:
- key_count: 1
  name: Aligned News Getbundle Example
  slug: aligned-news-getBundle-example
- key_count: 1
  name: Aligned News Getnewsfeed Example
  slug: aligned-news-getNewsFeed-example
- key_count: 1
  name: Aligned News Getreport Example
  slug: aligned-news-getReport-example
- key_count: 1
  name: Aligned News Getsignal Example
  slug: aligned-news-getSignal-example
- key_count: 1
  name: Aligned News Getstory Example
  slug: aligned-news-getStory-example
- key_count: 1
  name: Aligned News Listbundles Example
  slug: aligned-news-listBundles-example
- key_count: 1
  name: Aligned News Listreports Example
  slug: aligned-news-listReports-example
- key_count: 1
  name: Aligned News Listsections Example
  slug: aligned-news-listSections-example
- key_count: 1
  name: Aligned News Listsignals Example
  slug: aligned-news-listSignals-example
- key_count: 1
  name: Aligned News Liststories Example
  slug: aligned-news-listStories-example
- key_count: 1
  name: Aligned News Searchcontent Example
  slug: aligned-news-searchContent-example
features:
- AI-powered intelligence from 63 curated X lists
- Tracks 100,000+ accounts across AI, technology, and science
- Stories surface breaking AI news with full body content
- Signals provide early pattern detection with badges (bullish, caution, critical, signal, interview, vc, action)
- Reports deliver trend deep-dives and summaries
- Bundles group related stories around themes
- Section-organized news feed across all topics
- Full-text Search across stories, signals, and reports
- REST API gated behind Pro tier with Bearer alnw_ API keys
- Downloadable single-file MCP server for Claude Code, Claude Desktop, Cursor, and Windsurf
- Free tier exposes headlines, summaries, signal badges, and report summaries only
- Pro tier unlocks full content + API access
- Enterprise tier adds team access, priority support, and custom analysis
- Built on Fly.io (edge), Supabase (data), Clerk (auth and billing), Stripe (payments)
finops:
- has_sources: true
  method: derived
  name: Aligned News Finops
  primary_unit: subscription
  service_category: ''
  slug: aligned-news-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aligned-news.png
json_schemas:
- name: Bundle
  property_count: 5
  slug: aligned-news-bundle
- name: Report
  property_count: 6
  slug: aligned-news-report
- name: Section
  property_count: 3
  slug: aligned-news-section
- name: Signal
  property_count: 8
  slug: aligned-news-signal
- name: Story
  property_count: 9
  slug: aligned-news-story
json_structures:
- name: Aligned News Bundle Structure
  property_count: 5
  slug: aligned-news-bundle-structure
- name: Aligned News Report Structure
  property_count: 6
  slug: aligned-news-report-structure
- name: Aligned News Section Structure
  property_count: 3
  slug: aligned-news-section-structure
- name: Aligned News Signal Structure
  property_count: 8
  slug: aligned-news-signal-structure
- name: Aligned News Story Structure
  property_count: 9
  slug: aligned-news-story-structure
jsonld:
- class_count: 18
  name: Aligned News Context
  property_count: 9
  slug: aligned-news-context
layout: provider
modified: '2026-09-16'
name: Aligned News
nav: Providers
network: true
overview: 'Aligned News publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bundles API, Feed API, Reports API, and 5 more. Tagged areas include Artificial Intelligence, News, MCP, and Signals.


  The Aligned News catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aligned News'' developer surface includes authentication, getting-started guide, pricing, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: Aligned News Plans Pricing
  plan_count: 3
  slug: aligned-news-plans-pricing
- name: Aligned News Price Estimates
  plan_count: 0
  slug: aligned-news-price-estimates
random_paper: 14
rate_limits:
- limit_count: 5
  name: Aligned News Rate Limits
  slug: aligned-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Aligned News — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aligned-news-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 42.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.3
    catalog_earned_first_party: 12.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 51.1
    contract_governance: 9.8
    contract_quality: 67.4
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aligned-news/aligned-news-2026-06-20T171522.png
security:
- kind: authentication
  name: Aligned News Authentication
  slug: aligned-news-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Aligned News Domain Security
  slug: aligned-news-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aligned-news
tags:
- Artificial Intelligence
- News
- MCP
- Signals
website: https://alignednews.com/
---
