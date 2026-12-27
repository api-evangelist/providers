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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Pagerender Agentic Access
  operation_count: 30
  slug: pagerender-io-agentic-access
  summary_line: 30 operations · 12 acting
api_count: 1
apis:
- description: A Model Context Protocol server for crawler visibility and indexing, offered as a hosted remote server with browser sign-in and as the @pagerender/mcp npm package run locally with an API token. Read t
  name: Pagerender MCP Server
  slug: pagerender-mcp-server
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: What is cached, for how long, and how to drop it.
  name: Pagerender Cache API
  slug: pagerender-io-cache-api
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: What an edge integration polls or serves on the customer host.
  name: Pagerender Integrations API
  slug: pagerender-io-integrations-api
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: Facts with no account behind them.
  name: Pagerender Public API
  slug: pagerender-io-public-api
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: Turning a URL into crawler-ready HTML.
  name: Pagerender Render API
  slug: pagerender-io-render-api
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: What was rendered, and how it performed.
  name: Pagerender Reporting API
  slug: pagerender-io-reporting-api
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: Liveness, health and the description of the API itself.
  name: Pagerender Service API
  slug: pagerender-io-service-api
- baseURL: https://api.pagerender.io
  baseurl_source: declared
  description: Checks that answer a question about a site.
  name: Pagerender Tools API
  slug: pagerender-io-tools-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/pagerender-io/agentic-access/pagerender-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagerender-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pagerender-io/rate-limits/pagerender-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pagerender-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pagerender-io/plans/pagerender-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagerender-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/rules/pagerender-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pagerender-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/json-ld/pagerender-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagerender-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagerender-io/vocabulary/pagerender-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagerender-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagerender-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/data-model/pagerender-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagerender-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/pagerender-io/cli/pagerender-io-cli.yml
  title: ''
  type: CLI
  url: cli/pagerender-io-cli.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/conventions/pagerender-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pagerender-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/conventions/pagerender-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pagerender-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://pagerender.io/docs/api/
- group: design
  href: https://artifacts.apis.io/pagerender-io/lifecycle/pagerender-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pagerender-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/errors/pagerender-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagerender-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagerender-io/conformance/pagerender-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagerender-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagerender-io/llms/pagerender-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagerender-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pagerender-io/mcp/pagerender-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pagerender-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pagerender-io/mcp/pagerender-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagerender-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pagerender-io/well-known/pagerender-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagerender-io-security.txt
- group: auth
  href: https://artifacts.apis.io/pagerender-io/well-known/pagerender-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagerender-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pagerender-io/well-known/pagerender-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagerender-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagerender-io/hosts/pagerender-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pagerender-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pagerender-io/integrations/pagerender-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pagerender-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pagerender-io/vendors/pagerender-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pagerender-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pagerender-io/packages/pagerender-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pagerender-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pagerender-io/packages/pagerender-io-packages.yml
  title: ''
  type: Packages
  url: packages/pagerender-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://app.pagerender.io/security/
- group: auth
  href: https://artifacts.apis.io/pagerender-io/authentication/pagerender-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagerender-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pagerender-io/security/pagerender-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pagerender-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pagerender-io/security/pagerender-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagerender-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagerender.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pagerender.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://pagerender.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.pagerender.io/onboarding/
- group: commercial
  title: ''
  type: Pricing
  url: https://pagerender.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagerender.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagerender.io/terms/
- group: start
  title: ''
  type: SignUp
  url: https://app.pagerender.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.pagerender.io/login
- group: operate
  title: ''
  type: Support
  url: https://pagerender.io/contact/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/nmbrthirteen/pagerender-tools
- group: company
  title: ''
  type: About
  url: https://pagerender.io/about/
- group: build
  title: ''
  type: Integrations
  url: https://pagerender.io/integrations/
- group: other
  title: ''
  type: Leadership
  url: https://app.pagerender.io/team/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pagerender.io/privacy/
created: '2026-12-25'
description: Pagerender (pagerender.io) is a prerendering and indexing service for JavaScript-heavy websites, built first for large multi-brand iGaming platforms. It renders pages in real Chrome, caches the finished HTML and serves it to search engine and AI crawlers while visitors go straight to the origin, then reads each URL's index state from Google Search Console and works on what kept the page out. It ships a REST API described in OpenAPI 3.1, a hosted and npm-distributed MCP server, a CLI, edge integrations and a Chrome extension.
image: https://pagerender.io/favicon.ico
json_schemas:
- name: AnalyzeResult
  property_count: 18
  slug: pagerender-io-analyze-result
- name: Health
  property_count: 7
  slug: pagerender-io-health
- name: QuestionGap
  property_count: 19
  slug: pagerender-io-question-gap
- name: QueueStatus
  property_count: 5
  slug: pagerender-io-queue-status
- name: SiteReport
  property_count: 5
  slug: pagerender-io-site-report
- name: Stats
  property_count: 15
  slug: pagerender-io-stats
jsonld:
- class_count: 26
  name: Pagerender Io Context
  property_count: 135
  slug: pagerender-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.pagerender.io requiring OAuth; 36 tools listed.
  name: Pagerender MCP server
  slug: pagerender-mcp-server
modified: '2026-12-25'
name: Pagerender
nav: Providers
network: true
overview: 'Pagerender publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cache API, Integrations API, Public API, and 5 more. Tagged areas include Company, Prerendering, SEO, AI Crawlers, and Web Rendering.


  The Pagerender catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pagerender''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Pagerender Plans Pricing
  plan_count: 4
  slug: pagerender-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Pagerender Rate Limits
  slug: pagerender-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Pagerender API Rules
  rule_count: 76
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 9
  slug: pagerender-io-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 62.2
    discoverability: 86.7
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pagerender Authentication
  slug: pagerender-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Pagerender Domain Security
  slug: pagerender-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Pagerender Vulnerability Disclosure
  slug: pagerender-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: pagerender-audit-crawler-visibility
  slug: pagerender-io-audit-crawler-visibility
  url: https://artifacts.apis.io/pagerender-io/skills/pagerender-io-audit-crawler-visibility.md
- name: pagerender-queue-indexing
  slug: pagerender-io-queue-indexing
  url: https://artifacts.apis.io/pagerender-io/skills/pagerender-io-queue-indexing.md
- name: pagerender-render-and-cache
  slug: pagerender-io-render-and-cache
  url: https://artifacts.apis.io/pagerender-io/skills/pagerender-io-render-and-cache.md
slug: pagerender-io
tags:
- Company
- Prerendering
- SEO
- AI Crawlers
- Web Rendering
- Indexing
- Caching
- MCP
website: https://pagerender.io/
---
