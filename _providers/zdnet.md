---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ZDNet Agentic Access
  operation_count: 6
  slug: zdnet-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.zdnet.com
  baseurl_source: spec
  description: Artificial intelligence feeds
  name: ZDNet AI API
  slug: zdnet-ai-api
- baseURL: https://www.zdnet.com
  baseurl_source: spec
  description: Cloud computing feeds
  name: ZDNet Cloud API
  slug: zdnet-cloud-api
- baseURL: https://www.zdnet.com
  baseurl_source: spec
  description: General news feeds
  name: ZDNet News API
  slug: zdnet-news-api
- baseURL: https://www.zdnet.com
  baseurl_source: spec
  description: Security feeds
  name: ZDNet Security API
  slug: zdnet-security-api
artifact_total: 28
collections:
- collection_type: open
  name: ZDNet RSS Feed AI API
  slug: open-zdnet-ai-api
- collection_type: open
  name: ZDNet RSS Feed AI Cloud API
  slug: open-zdnet-cloud-api
- collection_type: open
  name: ZDNet RSS Feed AI News API
  slug: open-zdnet-news-api
- collection_type: open
  name: ZDNet RSS Feed API
  slug: open-zdnet-rss
- collection_type: open
  name: ZDNet RSS Feed AI Security API
  slug: open-zdnet-security-api
common:
- group: commercial
  href: https://artifacts.apis.io/zdnet/plans/zdnet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zdnet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zdnet/rate-limits/zdnet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zdnet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zdnet/finops/zdnet-finops.yml
  title: ''
  type: FinOps
  url: finops/zdnet-finops.yml
- group: agent
  href: https://artifacts.apis.io/zdnet/agentic-access/zdnet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zdnet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zdnet/security/zdnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zdnet-domain-security.yml
- group: company
  title: ZDNet Website
  type: Website
  url: https://www.zdnet.com/
- group: company
  title: About ZDNet
  type: About
  url: https://www.zdnet.com/about-zdnet/
- group: other
  title: News RSS Feed
  type: RSS
  url: https://www.zdnet.com/news/rss.xml
- group: other
  title: Security RSS Feed
  type: RSS
  url: https://www.zdnet.com/topic/security/rss.xml
- group: other
  title: Cloud RSS Feed
  type: RSS
  url: https://www.zdnet.com/topic/cloud/rss.xml
- group: other
  title: AI RSS Feed
  type: RSS
  url: https://www.zdnet.com/topic/artificial-intelligence/rss.xml
- group: other
  title: Developer RSS Feed
  type: RSS
  url: https://www.zdnet.com/topic/developer/rss.xml
- group: company
  title: Newsletters
  type: Newsletter
  url: https://www.zdnet.com/newsletters/
- group: other
  title: Editorial Team
  type: Team
  url: https://www.zdnet.com/meet-the-team/
- group: other
  title: Advertise
  type: Advertising
  url: https://www.zdnet.com/advertise/
- group: docs
  title: Editorial Guidelines
  type: EditorialGuidelines
  url: https://www.zdnet.com/article/zdnet-editorial-guidelines/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.zdnet.com/privacy-policy/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.zdnet.com/terms-of-use/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/ZDNet
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/zdnet-com
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/ZDNet
- group: other
  title: ZDNet Video Podcast on Apple Podcasts
  type: Podcast
  url: https://podcasts.apple.com/us/podcast/zdnet-video/id271364310
- group: design
  title: ZDNet Spectral Ruleset
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/zdnet/refs/heads/main/rules/zdnet-rules.yml
- group: design
  title: ZDNet Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/zdnet/refs/heads/main/vocabulary/zdnet-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/zdnet/terms/zdnet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zdnet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zdnet/privacy/zdnet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zdnet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zdnet/eligibility/zdnet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zdnet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zdnet/ai-preferences/zdnet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zdnet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zdnet/data-license/zdnet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zdnet-data-license.yml
created: '2024-01-01'
description: ZDNet is a business technology news website owned by Ziff Davis, covering enterprise IT, cybersecurity, cloud computing, hardware, software, and innovation for IT professionals and tech-savvy business leaders. ZDNet provides news, analysis, product reviews, and how-to guides. No public developer API is available; content is accessible via RSS feeds.
examples:
- key_count: 5
  name: Rss Rss Feed Example
  slug: rss-rss-feed-example
- key_count: 7
  name: Rss Rss Item Example
  slug: rss-rss-item-example
features:
- description: Latest enterprise IT news from ZDNet.
  name: RSS News Feed
- description: Filtered RSS feeds for security, cloud, AI, developer, and innovation topics.
  name: Topic-Specific Feeds
- description: Standard XML RSS 2.0 format for syndication.
  name: RSS 2.0 Format
finops:
- has_sources: false
  method: generated
  name: ZDNet Finops
  primary_unit: request
  service_category: API
  slug: zdnet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zdnet.png
json_schemas:
- name: RssFeed
  property_count: 5
  slug: rss-rss-feed
- name: RssItem
  property_count: 7
  slug: rss-rss-item
json_structures:
- name: Rss Rss Feed Structure
  property_count: 5
  slug: rss-rss-feed-structure
- name: Rss Rss Item Structure
  property_count: 7
  slug: rss-rss-item-structure
jsonld:
- class_count: 3
  name: Zdnet Rss Context
  property_count: 8
  slug: zdnet-rss-context
layout: provider
modified: '2026-05-19'
name: ZDNet
nav: Providers
network: true
overview: 'ZDNet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including AI API, Cloud API, News API, and 1 more. Tagged areas include Enterprise IT, Media, and Technology News.


  The ZDNet catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: ZDNet Plans Pricing
  plan_count: 3
  slug: zdnet-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: ZDNet Rate Limits
  slug: zdnet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ZDNet — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zdnet-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 18
  extends: []
  name: ZDNet API Rules
  rule_count: 18
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 13
  slug: zdnet-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 23.5
    contract_quality: 60.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/zdnet/zdnet-2026-06-20T201804.png
security:
- kind: domain-security
  name: ZDNet Domain Security
  slug: zdnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zdnet
tags:
- Enterprise IT
- Media
- Technology News
use_cases:
- description: Aggregate ZDNet articles into a news app or dashboard.
  name: News Aggregation
- description: Monitor specific topic feeds (security, cloud, AI) for industry tracking.
  name: Topic Monitoring
website: https://www.zdnet.com/
---
