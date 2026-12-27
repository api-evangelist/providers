---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://openapi.thordata.com/api/locations
  baseurl_source: declared
  description: Geo-targeting reference data - the countries, states, cities and ASNs available for each proxy product. Read this before setting a country, state or city on any collection call or in a proxy username,
  name: Thordata Locations API
  slug: thordata-locations-api
- baseURL: https://get-ip.thordata.net
  baseurl_source: declared
  description: Pull a batch of proxy endpoints as host:port pairs for the residential or unlimited product, filtered by country, state, city, protocol and session time, returned as plain text or JSON. Used to hand a
  name: Thordata Proxy IP Extract API
  slug: thordata-proxy-ip-extract-api
- baseURL: https://openapi.thordata.com/api
  baseurl_source: contract
  description: Balances and usage statistics
  name: Thordata Account API
  slug: thordata-account-api
- baseURL: https://openapi.thordata.com/api
  baseurl_source: contract
  description: Purchased proxy inventory
  name: Thordata Proxy API
  slug: thordata-proxy-api
- baseURL: https://openapi.thordata.com/api
  baseurl_source: contract
  description: Proxy sub-user lifecycle and per-user usage
  name: Thordata Proxy Users API
  slug: thordata-proxy-users-api
- baseURL: https://scraperapi.thordata.com
  baseurl_source: declared
  description: Real-time search engine results
  name: Thordata SERP API
  slug: thordata-serp-api-api
- baseURL: https://openapi.thordata.com/api/web-scraper-api
  baseurl_source: contract
  description: Task lifecycle for the Web Scraper API
  name: Thordata Tasks API
  slug: thordata-tasks-api
- baseURL: https://scraperapi.thordata.com
  baseurl_source: declared
  description: Pre-built site scrapers launched as asynchronous tasks
  name: Thordata Web Scraper API
  slug: thordata-web-scraper-api-api
- baseURL: https://openapi.thordata.com/api
  baseurl_source: contract
  description: IP whitelisting for password-free proxy authentication
  name: Thordata Whitelist API
  slug: thordata-whitelist-api
- baseURL: https://scraperapi.thordata.com
  baseurl_source: contract
  description: The Public API API from Thordata — 1 operation(s) for public api.
  name: Thordata Public API
  slug: thordata-public-api-api
- baseURL: https://scraperapi.thordata.com
  baseurl_source: contract
  description: The Universal API API from Thordata — 1 operation(s) for universal api.
  name: Thordata Universal API
  slug: thordata-universal-api-api
artifact_total: 29
asyncapis:
- description: ''
  name: Thordata Web Scraper Webhooks
  slug: thordata-web-scraper-webhooks
collections:
- collection_type: open
  name: Thordata Locations API
  slug: open-thordata-locations-api
- collection_type: open
  name: Thordata Proxy IP Extract API
  slug: open-thordata-proxy-extract-api
- collection_type: open
  name: Thordata Public API
  slug: open-thordata-public-api
- collection_type: open
  name: Thordata Scraper API
  slug: open-thordata-scraper-api
- collection_type: open
  name: Thordata Universal Scraping API / Web Unlocker
  slug: open-thordata-universal-api
- collection_type: open
  name: Thordata Web Scraper API - Tasks
  slug: open-thordata-web-scraper-tasks
common:
- group: company
  title: ''
  type: Website
  url: https://www.thordata.com/
- group: other
  href: https://artifacts.apis.io/thordata/overlays/thordata-scraper-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thordata-scraper-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thordata/skills/thordata-serp-search.md
  title: ''
  type: AgentSkill
  url: skills/thordata-serp-search.md
- group: other
  href: https://artifacts.apis.io/thordata/overlays/thordata-universal-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thordata-universal-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thordata/skills/thordata-scrape-page.md
  title: ''
  type: AgentSkill
  url: skills/thordata-scrape-page.md
- group: other
  href: https://artifacts.apis.io/thordata/overlays/thordata-web-scraper-tasks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thordata-web-scraper-tasks-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thordata/skills/thordata-run-scraper-task.md
  title: ''
  type: AgentSkill
  url: skills/thordata-run-scraper-task.md
- group: other
  href: https://artifacts.apis.io/thordata/overlays/thordata-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thordata-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thordata/skills/thordata-manage-proxy-users.md
  title: ''
  type: AgentSkill
  url: skills/thordata-manage-proxy-users.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.thordata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.thordata.com/doc/overview
- group: docs
  title: ''
  type: APIReference
  url: https://thordata.github.io/thordata-sdk-spec/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.thordata.com/doc/scraping/serp-api/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://www.thordata.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.thordata.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thordata
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thordata.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.thordata.com/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.thordata.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thordata.com/service-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thordata.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.thordata.com/security-vulnerabilities-reward-program
- group: auth
  href: https://artifacts.apis.io/thordata/security/thordata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thordata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thordata/security/thordata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thordata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thordata/authentication/thordata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thordata-authentication.yml
- group: design
  href: https://artifacts.apis.io/thordata/conventions/thordata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thordata-conventions.yml
- group: design
  href: https://artifacts.apis.io/thordata/errors/thordata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thordata-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/thordata/rate-limits/thordata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thordata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thordata/plans/thordata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thordata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thordata/lifecycle/thordata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thordata-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/thordata/changelog/thordata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thordata-changelog.yml
- group: design
  href: https://artifacts.apis.io/thordata/conformance/thordata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thordata-conformance.yml
- group: design
  href: https://artifacts.apis.io/thordata/data-model/thordata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thordata-data-model.yml
- group: build
  href: https://artifacts.apis.io/thordata/packages/thordata-packages.yml
  title: ''
  type: Packages
  url: packages/thordata-packages.yml
- group: build
  href: https://artifacts.apis.io/thordata/packages/thordata-packages.yml
  title: ''
  type: SDKs
  url: packages/thordata-packages.yml
- group: start
  href: https://artifacts.apis.io/thordata/sandbox/thordata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thordata-sandbox.yml
- group: design
  href: https://artifacts.apis.io/thordata/asyncapi/thordata-web-scraper-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thordata-web-scraper-webhooks.yml
- group: build
  href: https://artifacts.apis.io/thordata/mcp/thordata-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thordata-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thordata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/thordata/llms/thordata-llms.txt
  title: ''
  type: LLMSTxt
  url: llms/thordata-llms.txt
- group: agent
  title: ''
  type: LLMSTxt
  url: https://doc.thordata.com/doc/llms.txt
- group: commercial
  href: https://artifacts.apis.io/thordata/terms/thordata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thordata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thordata/privacy/thordata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thordata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thordata/eligibility/thordata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thordata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thordata/ai-preferences/thordata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thordata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thordata/data-license/thordata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thordata-data-license.yml
created: '2026-07-23'
description: 'Web data collection infrastructure combining a global proxy network with four HTTP collection APIs. The proxy side spans residential, ISP, datacenter, mobile and high-bandwidth pools reached through a gateway with per-product ports, geo-targeting encoded in the username, and either Basic auth or IP whitelisting. The API side is a SERP API across Google, Bing, Yandex and DuckDuckGo; a Universal Scraping API and Web Unlocker for JavaScript-rendered and blocked pages; a Web Scraper API of pre-built extractors for Amazon, LinkedIn, TikTok, Zillow, Crunchbase and sixteen more sites, run as asynchronous tasks with cron scheduling and webhook callbacks; and a remote Scraping Browser driven over the Chrome DevTools Protocol from Puppeteer, Playwright or Selenium. A public management API covers account balances, proxy inventory, proxy sub-user provisioning with traffic caps, IP whitelisting and geo-targeting reference data. Thordata maintains a canonical cross-language SDK specification
  on GitHub that drives official Python, JavaScript, Go and Java clients, publishes an OpenAPI generated from it, ships an official LangChain tool pack and a Firecrawl-compatible layer, and serves a full markdown documentation index at llms.txt. Billing is prepaid and unusual in one respect that matters to automated consumers: only a 200 response is charged, so failed and empty collections cost nothing.'
finops:
- has_sources: true
  method: derived
  name: Thordata Finops
  primary_unit: ''
  service_category: ''
  slug: thordata-finops
  template: true
image: https://www.thordata.com/logo.png
layout: provider
modified: '2026-08-11'
name: Thordata
nav: Providers
network: true
overview: 'Thordata publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Locations API, Proxy IP Extract API, Account API, and 8 more. Tagged areas include Proxy Network, Web Scraping, Data Extraction, SERP, and Search data.


  The Thordata catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Thordata''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Thordata Plans Pricing
  plan_count: 0
  slug: thordata-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Thordata Rate Limits
  slug: thordata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Thordata API Rules
  rule_count: 64
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 8
  slug: thordata-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.17
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 20.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thordata/thordata-2026-08-17T082346.png
security:
- kind: authentication
  name: Thordata Authentication
  slug: thordata-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Thordata Domain Security
  slug: thordata-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Thordata Vulnerability Disclosure
  slug: thordata-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Provision and meter Thordata proxy sub-users
  slug: thordata-manage-proxy-users
  url: https://artifacts.apis.io/thordata/skills/thordata-manage-proxy-users.md
- name: Run a Thordata Web Scraper task and collect the results
  slug: thordata-run-scraper-task
  url: https://artifacts.apis.io/thordata/skills/thordata-run-scraper-task.md
- name: Fetch a blocked or JavaScript-heavy page with the Thordata Universal Scraping API
  slug: thordata-scrape-page
  url: https://artifacts.apis.io/thordata/skills/thordata-scrape-page.md
- name: Collect search engine results with the Thordata SERP API
  slug: thordata-serp-search
  url: https://artifacts.apis.io/thordata/skills/thordata-serp-search.md
slug: thordata
tags:
- Proxy Network
- Web Scraping
- Data Extraction
- SERP
- Search data
- Web unblocking
- Residential Proxies
- Mobile Proxies
- ISP Proxies
- Datacenter Proxies
- Scraping Browser
- Data-for-AI
- RAG data pipelines
- Web Data
website: https://www.thordata.com/
---
