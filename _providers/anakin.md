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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Anakin Agentic Access
  operation_count: 34
  slug: anakin-agentic-access
  summary_line: 34 operations · 16 acting
api_count: 1
apis:
- description: Remote MCP server documented in the Anakin llms-full.txt at https://mcp.anakin.io/mcp; an anonymous tools/list returned HTTP 401 invalid_token ("Missing Authorization header"), so its tool schemas nee
  name: Anakin MCP Server
  slug: anakin-mcp-server
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: 'Multi-stage AI research: search, scrape citations, extract structured data.'
  name: Anakin Agentic Search API
  slug: anakin-agentic-search-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Compare how multiple AI answer engines respond to the same question.
  name: Anakin AI Visibility API
  slug: anakin-ai-visibility-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Natural-language AI agent that drives a real cloud browser to navigate, interact, and extract.
  name: Anakin Browser Automation API
  slug: anakin-browser-automation-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Saved, encrypted login states reused across Scrape, Crawl, Monitoring, and Browser Automation.
  name: Anakin Browser Sessions API
  slug: anakin-browser-sessions-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Bulk-fetch markdown across many pages of a site.
  name: Anakin Crawl API
  slug: anakin-crawl-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Discover a site's URL structure — internal links, external links, and counts.
  name: Anakin Map API
  slug: anakin-map-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Scheduled website/page/Wire-action watchers that alert on detected changes.
  name: Anakin Monitoring API
  slug: anakin-monitoring-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Single-page web extraction — markdown or AI-structured JSON.
  name: Anakin Scrape API
  slug: anakin-scrape-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Synchronous AI-powered web search with citations.
  name: Anakin Search API
  slug: anakin-search-api
- baseURL: https://api.anakin.io/v1
  baseurl_source: declared
  description: Catalog of pre-built read/write automation actions across hundreds of websites, plus identity/credential management and on-demand action building.
  name: Anakin Wire API
  slug: anakin-wire-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/anakin/agentic-access/anakin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anakin-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anakin/rate-limits/anakin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anakin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anakin/plans/anakin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anakin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anakin/rules/anakin-rules.yml
  title: ''
  type: Spectral
  url: rules/anakin-rules.yml
- group: design
  href: https://artifacts.apis.io/anakin/json-ld/anakin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anakin-context.jsonld
- group: design
  href: https://artifacts.apis.io/anakin/vocabulary/anakin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anakin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anakin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anakin/data-model/anakin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anakin-data-model.yml
- group: build
  href: https://artifacts.apis.io/anakin/cli/anakin-cli.yml
  title: ''
  type: CLI
  url: cli/anakin-cli.yml
- group: operate
  href: https://artifacts.apis.io/anakin/changelog/anakin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anakin-changelog.yml
- group: design
  href: https://artifacts.apis.io/anakin/conventions/anakin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anakin-conventions.yml
- group: design
  href: https://artifacts.apis.io/anakin/conventions/anakin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anakin-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://anakin.io/security
- group: operate
  href: https://artifacts.apis.io/anakin/lifecycle/anakin-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/anakin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anakin/lifecycle/anakin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anakin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anakin/errors/anakin-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/anakin-error-codes.yml
- group: design
  href: https://artifacts.apis.io/anakin/errors/anakin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anakin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anakin/conformance/anakin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anakin-conformance.yml
- group: other
  href: https://artifacts.apis.io/anakin/overlays/anakin-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anakin-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/anakin/llms/anakin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anakin-llms.txt
- group: build
  href: https://artifacts.apis.io/anakin/mcp/anakin-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anakin-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anakin/mcp/anakin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anakin-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anakin/well-known/anakin-staging-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anakin-staging-app-security.txt
- group: auth
  href: https://artifacts.apis.io/anakin/well-known/anakin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anakin-security.txt
- group: agent
  href: https://artifacts.apis.io/anakin/well-known/anakin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anakin-well-known.yml
- group: other
  href: https://artifacts.apis.io/anakin/hosts/anakin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anakin-hosts.yml
- group: build
  href: https://artifacts.apis.io/anakin/integrations/anakin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anakin-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/anakin/packages/anakin-packages.yml
  title: ''
  type: SDKs
  url: packages/anakin-packages.yml
- group: build
  href: https://artifacts.apis.io/anakin/packages/anakin-packages.yml
  title: ''
  type: Packages
  url: packages/anakin-packages.yml
- group: auth
  href: https://artifacts.apis.io/anakin/authentication/anakin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anakin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anakin/security/anakin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anakin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anakin/security/anakin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anakin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anakin/security/anakin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anakin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anakin.io
- group: docs
  title: ''
  type: Documentation
  url: https://anakin.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anakin.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://anakin.io/docs/documentation/getting-started
- group: company
  title: ''
  type: Blog
  url: https://anakin.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://anakin.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://anakin.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://anakin.io/signup
- group: start
  title: ''
  type: Login
  url: https://anakin.io/login
- group: operate
  title: ''
  type: Support
  url: https://anakin.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://anakin.io/status
- group: auth
  title: ''
  type: Security
  url: https://anakin.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anakin.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anakin.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Anakin-Inc
- group: agent
  title: ''
  type: LLMsTxt
  url: https://anakin.io/llms.txt
created: '2026-12-09'
description: Anakin (Anakin.io, operated by Anakin Inc, YC S21) provides a web scraping and web data API built for AI agents. One API key turns any website into clean, agent-ready data -- Markdown, HTML, JSON or screenshots -- through URL scraping, crawling, site mapping, agentic search, managed browser sessions and pre-built Wire actions for popular sites, with proxies, anti-bot bypass and CAPTCHA solving handled by the platform. A keyless Zero Touch tier lets an agent make a first unauthenticated call before adding a key.
image: https://anakin.io/og-image.png
json_schemas:
- name: BrowserTaskRequest
  property_count: 7
  slug: anakin-browser-task-request
- name: CrawlRequest
  property_count: 9
  slug: anakin-crawl-request
- name: MapRequest
  property_count: 8
  slug: anakin-map-request
- name: MonitorCreateRequest
  property_count: 24
  slug: anakin-monitor-create-request
- name: ScrapeRequest
  property_count: 7
  slug: anakin-scrape-request
- name: WireBuildRequest
  property_count: 6
  slug: anakin-wire-build-request
jsonld:
- class_count: 35
  name: Anakin Context
  property_count: 99
  slug: anakin-context
layout: provider
mcp_servers:
- description: Anakin publishes an official hosted MCP server at https://mcp.anakin.io/mcp (Streamable HTTP, OAuth 2.1 with PKCE and Dynamic Client Registration, API-key headers not accepted) and an open-source loca
  name: Anakin MCP Server
  slug: anakin-mcp-server
modified: '2026-12-09'
name: Anakin
nav: Providers
network: true
overview: 'Anakin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agentic Search API, AI Visibility API, Browser Automation API, and 8 more. Tagged areas include Company, Web Scraping, Web Crawling, Web Data, and AI Agents.


  The Anakin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anakin''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: Anakin Plans Pricing
  plan_count: 4
  slug: anakin-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 19
  name: Anakin Rate Limits
  slug: anakin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Anakin API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 3
  slug: anakin-rules
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.87
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Anakin Authentication
  slug: anakin-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Anakin Domain Security
  slug: anakin-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Anakin Vulnerability Disclosure
  slug: anakin-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Anakin Trust Center
  slug: anakin-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: anakin
  slug: anakin
slug: anakin
tags:
- Company
- Web Scraping
- Web Crawling
- Web Data
- AI Agents
- Search
- Browser Automation
- Y Combinator
website: https://anakin.io
---
