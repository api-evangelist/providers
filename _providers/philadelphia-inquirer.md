---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: The Philadelphia Inquirer Agentic Access
  operation_count: 11
  slug: philadelphia-inquirer-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 3
apis:
- baseURL: https://www.inquirer.com/arc/outboundfeeds/rss
  baseurl_source: declared
  description: Site-wide and per-category RSS feeds.
  name: The Philadelphia Inquirer Feeds API
  slug: philadelphia-inquirer-feeds-api
- baseURL: https://www.inquirer.com/arc/outboundfeeds/rss
  baseurl_source: declared
  description: Liveness and readiness probes.
  name: The Philadelphia Inquirer Health API
  slug: philadelphia-inquirer-health-api
- baseURL: https://www.inquirer.com/arc/outboundfeeds/rss
  baseurl_source: declared
  description: Model Context Protocol surface.
  name: The Philadelphia Inquirer MCP API
  slug: philadelphia-inquirer-mcp-api
- baseURL: https://www.inquirer.com/arc/outboundfeeds/rss
  baseurl_source: declared
  description: XML sitemaps and sitemap indexes.
  name: The Philadelphia Inquirer Sitemaps API
  slug: philadelphia-inquirer-sitemaps-api
artifact_total: 48
collections:
- collection_type: open
  name: Dewey MCP
  slug: open-dewey-mcp
- collection_type: open
  name: Dewey MCP Feeds API
  slug: open-philadelphia-inquirer-feeds-api
- collection_type: open
  name: Dewey MCP Feeds Health API
  slug: open-philadelphia-inquirer-health-api
- collection_type: open
  name: Dewey Feeds MCP API
  slug: open-philadelphia-inquirer-mcp-api
- collection_type: open
  name: Dewey MCP Feeds Sitemaps API
  slug: open-philadelphia-inquirer-sitemaps-api
- collection_type: open
  name: The Philadelphia Inquirer RSS Feeds
  slug: open-rss
- collection_type: open
  name: The Philadelphia Inquirer Sitemaps
  slug: open-sitemaps
common:
- group: commercial
  href: https://artifacts.apis.io/philadelphia-inquirer/plans/philadelphia-inquirer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/philadelphia-inquirer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/philadelphia-inquirer/rate-limits/philadelphia-inquirer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/philadelphia-inquirer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/philadelphia-inquirer/finops/philadelphia-inquirer-finops.yml
  title: ''
  type: FinOps
  url: finops/philadelphia-inquirer-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/phillymedia/dewey-mcp/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/phillymedia/dewey-mcp/blob/main/docs/contributing.md
- group: agent
  href: https://artifacts.apis.io/philadelphia-inquirer/agentic-access/philadelphia-inquirer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/philadelphia-inquirer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/philadelphia-inquirer/security/philadelphia-inquirer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/philadelphia-inquirer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inquirer.com
- group: company
  title: ''
  type: About
  url: https://about.inquirer.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phillymedia
- group: other
  title: iOS App
  type: MobileApp
  url: https://apps.apple.com/us/app/the-philadelphia-inquirer/id1495601779
- group: other
  title: Android App
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.philly.philly_native_android
- group: company
  title: ''
  type: Newsletter
  url: https://www.inquirer.com/newsletters/
- group: other
  title: ''
  type: Subscribe
  url: https://www.inquirer.com/subscribe/
- group: company
  title: ''
  type: Careers
  url: https://www.inquirer.com/careers/
- group: other
  title: The Lenfest Institute for Journalism
  type: ParentOrganization
  url: https://www.lenfestinstitute.org
- group: other
  title: ''
  type: Customers
  url: ''
- group: other
  title: ''
  type: Awards
  url: ''
- group: build
  title: Dewey MCP Server
  type: GitHubRepository
  url: https://github.com/phillymedia/dewey-mcp
- group: build
  title: Dewey AI Librarian
  type: GitHubRepository
  url: https://github.com/phillymedia/dewey-ai
- group: build
  title: Vestapol (web data to SQL)
  type: GitHubRepository
  url: https://github.com/phillymedia/vestapol
- group: build
  title: Inquirer Data Engineering Handbook
  type: GitHubRepository
  url: https://github.com/phillymedia/data-engineering-handbook
- group: build
  title: Inquirer API GitHub Pages (Swagger UI shell, unconfigured)
  type: GitHubRepository
  url: https://github.com/phillymedia/inquirer-api.github.io
- group: other
  title: ''
  type: X
  url: https://x.com/PhillyInquirer
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/philly.com
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/phillyinquirer/
- group: company
  title: ''
  type: Blog
  url: https://www.inquirer.com/arc/outboundfeeds/rss/?outputType=xml
created: '2026-05-23'
description: The Philadelphia Inquirer is the largest newspaper in Pennsylvania, owned by the nonprofit Lenfest Institute for Journalism. Inquirer.com publishes Philadelphia, regional, national, and world news, sports, business, opinion, arts, food, and obituaries. The Inquirer does not operate a public commercial developer program. Programmatic surfaces are limited to Arc XP-generated RSS feeds, news sitemaps, and a small set of open-source repositories from its `phillymedia` GitHub organization, including the `dewey-mcp` Model Context Protocol server that wraps an Azure AI Search index of the Inquirer archive.
examples:
- key_count: 2
  name: Dewey Mcp Searcharchive Example
  slug: dewey-mcp-searchArchive-example
- key_count: 2
  name: Rss Getcategoryrssfeed Example
  slug: rss-getCategoryRssFeed-example
- key_count: 2
  name: Rss Getsiterssfeed Example
  slug: rss-getSiteRssFeed-example
- key_count: 2
  name: Sitemaps Getnewssitemap Example
  slug: sitemaps-getNewsSitemap-example
- key_count: 2
  name: Sitemaps Getsitemapindex Example
  slug: sitemaps-getSitemapIndex-example
features:
- description: Site-wide and per-category RSS 2.0 feeds generated by Arc XP outbound feeds, updated hourly.
  name: RSS Feeds
- description: Google News sitemap exposing the most recent articles for crawler discovery.
  name: News Sitemap
- description: Sitemap index with hundreds of dated child sitemaps spanning roughly two years of inquirer.com URLs.
  name: Sitemap Index
- description: LLM-powered archive search assistant built on Azure OpenAI, Azure AI Search, and Azure Blob Storage; cites article sources.
  name: Dewey AI Librarian
- description: FastMCP server exposing a single `search_archive` tool over the Inquirer archive index.
  name: Dewey MCP Server
- description: Native iOS and Android apps for reading Inquirer.com content.
  name: Mobile Apps
- description: Topical email newsletters across news, sports, business, food, and opinion.
  name: Newsletters
- description: Daily replica e-edition of the printed newspaper for subscribers.
  name: E-Edition
- description: Searchable obituaries and statutory legal notices sections.
  name: Obituaries and Legal Notices
finops:
- has_sources: false
  method: generated
  name: The Philadelphia Inquirer Finops
  primary_unit: ''
  service_category: ''
  slug: philadelphia-inquirer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/philadelphia-inquirer.png
integrations:
- description: Inquirer.com is published on Arc Publishing (Arc XP); RSS and sitemap surfaces are generated by Arc's outbound feeds.
  name: Arc XP
- description: Dewey indexes Inquirer articles into Azure AI Search and queries it via the FastMCP server.
  name: Azure AI Search
- description: Dewey AI uses Azure OpenAI for embeddings and chat completions over retrieved article chunks.
  name: Azure OpenAI
- description: The Inquirer's Data Engineering team uses dbt as a primary transformation tool, per the public data-engineering-handbook.
  name: dbt
- description: dbt models target BigQuery as the analytics warehouse.
  name: BigQuery
- description: The Inquirer is a founding member of Spotlight PA, a Pennsylvania investigative-journalism collaboration.
  name: Spotlight PA
json_schemas:
- name: Dewey Search Result
  property_count: 8
  slug: dewey-search-result
- name: Philadelphia Inquirer RSS Item
  property_count: 8
  slug: rss-item
- name: Philadelphia Inquirer Sitemap URL
  property_count: 5
  slug: sitemap-url
json_structures:
- name: Rss Item Structure
  property_count: 0
  slug: rss-item-structure
jsonld:
- class_count: 0
  name: Philadelphia Inquirer Context
  property_count: 5
  slug: philadelphia-inquirer-context
layout: provider
modified: '2026-05-23'
name: The Philadelphia Inquirer
nav: Providers
network: true
overview: 'The Philadelphia Inquirer publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Feeds API, Health API, MCP API, and 1 more. Tagged areas include News, News Media, Newspaper, Journalism, and Philadelphia.


  The The Philadelphia Inquirer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Philadelphia Inquirer''s developer surface includes engineering blog and 24 more developer resources.'
plans:
- name: The Philadelphia Inquirer Plans Pricing
  plan_count: 1
  slug: philadelphia-inquirer-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: The Philadelphia Inquirer Rate Limits
  slug: philadelphia-inquirer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Philadelphia Inquirer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: philadelphia-inquirer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: The Philadelphia Inquirer — rss rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: rss-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.6
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 25.0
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/philadelphia-inquirer/philadelphia-inquirer-2026-06-20T191649.png
security:
- kind: domain-security
  name: The Philadelphia Inquirer Domain Security
  slug: philadelphia-inquirer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: philadelphia-inquirer
tags:
- News
- News Media
- Newspaper
- Journalism
- Philadelphia
- Pennsylvania
- Local News
- RSS
- Sitemap
- Arc Publishing
- MCP
use_cases:
- description: Aggregators and readers pull Inquirer headlines and full article HTML via RSS feeds.
  name: News Aggregation
- description: Google News, Bing, and other crawlers consume the news sitemap and sitemap index for article discovery.
  name: Search Engine Indexing
- description: Newsroom staff and partners search the Inquirer archive via the Dewey AI librarian and Dewey MCP.
  name: Local Journalism Archive Search
- description: AI agents that speak MCP can connect to Dewey MCP to query the Inquirer archive as part of larger research workflows.
  name: AI Agent Integration
- description: Per-category RSS feeds (sports, politics, business, opinion) power topical syndication on third-party sites.
  name: Sports and Politics Syndication
website: https://www.inquirer.com
---
