---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Crawlbase Agentic Access
  operation_count: 11
  slug: crawlbase-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.crawlbase.com
  baseurl_source: declared
  description: Fetch any URL through the rotating proxy network, optionally rendered.
  name: Crawlbase Crawling API
  slug: crawlbase-crawling-api-api
- baseURL: https://api.crawlbase.com
  baseurl_source: declared
  description: Publicly visible email discovery for a domain (legacy).
  name: Crawlbase Leads API
  slug: crawlbase-leads-api-api
- baseURL: https://api.crawlbase.com
  baseurl_source: declared
  description: Ready-made structured-data extractors for supported sites (legacy).
  name: Crawlbase Scraper API
  slug: crawlbase-scraper-api-api
- baseURL: https://api.crawlbase.com
  baseurl_source: declared
  description: Rendered page screenshots in headless Chrome (legacy).
  name: Crawlbase Screenshots API
  slug: crawlbase-screenshots-api-api
- baseURL: https://api.crawlbase.com
  baseurl_source: declared
  description: Retrieve, list, and delete previously stored crawls.
  name: Crawlbase Storage API
  slug: crawlbase-storage-api-api
artifact_total: 19
collections:
- collection_type: open
  name: Crawlbase Crawling API API
  slug: open-crawlbase-crawling-api-api
- collection_type: open
  name: Crawlbase Crawling API Leads API API
  slug: open-crawlbase-leads-api-api
- collection_type: open
  name: Crawlbase Crawling API Scraper API API
  slug: open-crawlbase-scraper-api-api
- collection_type: open
  name: Crawlbase Crawling API Screenshots API API
  slug: open-crawlbase-screenshots-api-api
- collection_type: open
  name: Crawlbase Crawling API Storage API API
  slug: open-crawlbase-storage-api-api
- collection_type: open
  name: Crawlbase API
  slug: open-crawlbase
common:
- group: other
  href: https://artifacts.apis.io/crawlbase/capabilities/crawlbase-capability-edges.yml
  title: Crawlbase Business Capability Map
  type: CapabilityMap
  url: capabilities/crawlbase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crawlbase/agentic-access/crawlbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crawlbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crawlbase/security/crawlbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crawlbase/authentication/crawlbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlbase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crawlbase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crawlbase
- group: company
  title: ''
  type: Website
  url: https://crawlbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlbase.com/docs
- group: commercial
  href: https://artifacts.apis.io/crawlbase/plans/crawlbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crawlbase/rate-limits/crawlbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlbase/finops/crawlbase-finops.yml
  title: ''
  type: FinOps
  url: finops/crawlbase-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://crawlbase.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crawlbase/crawlbase-codex-plugin
created: '2026-07-12'
description: Crawlbase (formerly ProxyCrawl) is a web crawling and scraping platform that fetches any web page through a large rotating proxy network with optional headless-Chrome JavaScript rendering, returning raw HTML, Markdown, screenshots, or structured JSON. A single token-authenticated REST host (api.crawlbase.com) exposes the Crawling API, a Scraper API of ready-made site extractors, Cloud Storage for crawled pages, a Screenshots API, and a Leads API for domain email discovery.
finops:
- has_sources: true
  method: generated
  name: Crawlbase Finops
  primary_unit: ''
  service_category: Web Data and Scraping
  slug: crawlbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crawlbase.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.crawlbase.com over HTTP.
  name: Crawlbase MCP Server
  slug: crawlbase
modified: '2026-09-16'
name: Crawlbase
nav: Providers
network: true
overview: 'Crawlbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Crawling API, Leads API, Scraper API, and 2 more. Tagged areas include Web Scraping, Web Crawling, Web Intelligence, Data Extraction, and Proxy.


  The Crawlbase catalog on APIs.io includes 1 Spectral governance ruleset.


  Crawlbase''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Crawlbase Plans Pricing
  plan_count: 10
  slug: crawlbase-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: Crawlbase Rate Limits
  slug: crawlbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Crawlbase API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: crawlbase-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crawlbase/crawlbase-2026-07-25T210650.png
security:
- kind: authentication
  name: Crawlbase Authentication
  slug: crawlbase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Crawlbase Domain Security
  slug: crawlbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crawlbase
tags:
- Web Scraping
- Web Crawling
- Web Intelligence
- Data Extraction
- Proxy
- Scraper API
- Data Collection
- SERP
- Web Data
website: https://crawlbase.com/
---
