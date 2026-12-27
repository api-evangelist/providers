---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: decuff Agentic Access
  operation_count: 9
  slug: decuff-agentic-access
  summary_line: 9 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: OpenAI- and Anthropic-compatible inference API for decuff's abliterated open-weight models. The docs list POST /v1/chat/completions, POST /v1/responses, POST /v1/messages, POST /v1/messages/count_toke
  name: decuff Inference API
  slug: decuff-inference-api
- baseURL: https://api.decuff.ai
  baseurl_source: declared
  description: Search, page reads, field extraction, site maps, crawls, long jobs and cloud browser sessions, on the regular network or through Tor.
  name: decuff Web, Tor and cloud browser API
  slug: decuff-web-tor-and-cloud-browser-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/decuff/agentic-access/decuff-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decuff-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/decuff/rate-limits/decuff-web-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decuff-web-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/decuff/rate-limits/decuff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decuff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/decuff/plans/decuff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decuff-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/decuff/rules/decuff-rules.yml
  title: ''
  type: Spectral
  url: rules/decuff-rules.yml
- group: design
  href: https://artifacts.apis.io/decuff/json-ld/decuff-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/decuff-context.jsonld
- group: design
  href: https://artifacts.apis.io/decuff/vocabulary/decuff-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/decuff-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/decuff/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/decuff/data-model/decuff-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decuff-data-model.yml
- group: design
  href: https://artifacts.apis.io/decuff/conventions/decuff-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decuff-conventions.yml
- group: operate
  href: https://artifacts.apis.io/decuff/lifecycle/decuff-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/decuff-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/decuff/lifecycle/decuff-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decuff-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/decuff/errors/decuff-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/decuff-error-codes.yml
- group: design
  href: https://artifacts.apis.io/decuff/errors/decuff-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decuff-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decuff/conformance/decuff-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decuff-conformance.yml
- group: other
  href: https://artifacts.apis.io/decuff/overlays/decuff-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decuff-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/decuff/llms/decuff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decuff-llms.txt
- group: build
  href: https://artifacts.apis.io/decuff/mcp/decuff-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/decuff-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/decuff/mcp/decuff-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/decuff-mcp.yml
- group: other
  href: https://artifacts.apis.io/decuff/hosts/decuff-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decuff-hosts.yml
- group: build
  href: https://artifacts.apis.io/decuff/integrations/decuff-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/decuff-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/decuff/vendors/decuff-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decuff-vendors.yml
- group: build
  href: https://artifacts.apis.io/decuff/packages/decuff-packages.yml
  title: ''
  type: SDKs
  url: packages/decuff-packages.yml
- group: build
  href: https://artifacts.apis.io/decuff/packages/decuff-packages.yml
  title: ''
  type: Packages
  url: packages/decuff-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.decuff.ai</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/decuff
- group: auth
  href: https://artifacts.apis.io/decuff/authentication/decuff-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decuff-authentication.yml
- group: auth
  href: https://artifacts.apis.io/decuff/security/decuff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decuff-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decuff.ai
- group: docs
  title: ''
  type: Documentation
  url: https://decuff.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://decuff.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://decuff.ai/docs#docs-quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://decuff.ai/models
- group: start
  title: ''
  type: Sandbox
  url: https://decuff.ai/playground
- group: operate
  title: ''
  type: StatusPage
  url: https://decuff.ai/status
- group: operate
  title: ''
  type: Support
  url: https://decuff.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://decuff.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://decuff.ai/privacy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://decuff.ai/aup
- group: company
  title: ''
  type: Twitter
  url: https://x.com/decuffai
created: '2026-12-15'
description: decuff is a Y Combinator-backed security AI provider, operated by Datost Inc. (a US company), that serves abliterated open-weight models for offensive security, pentesting and coding agents through a single OpenAI- and Anthropic-compatible API (base URLs https://api.decuff.ai/v1 and https://api.decuff.ai). It advertises zero-retention inference, a browser playground, web tools (search, fetch, crawl, extract) and Breach, a multi-harness AI pentesting service run against systems the customer authorizes.
image: https://decuff.ai/assets/brand/og.png?v=2
json_schemas:
- name: BrowserPage
  property_count: 18
  slug: decuff-browser-page
- name: BrowserRequest
  property_count: 0
  slug: decuff-browser-request
- name: CrawlLine
  property_count: 0
  slug: decuff-crawl-line
- name: CrawlResponse
  property_count: 12
  slug: decuff-crawl-response
- name: JobsRequest
  property_count: 0
  slug: decuff-jobs-request
- name: SearchResponse
  property_count: 10
  slug: decuff-search-response
jsonld:
- class_count: 28
  name: Decuff Context
  property_count: 89
  slug: decuff-context
layout: provider
mcp_servers:
- description: decuff documents an MCP server ("decuff-web", npm package name @decuff/web-mcp, version 0.9.3) that "runs on your machine over stdio and calls this API with your key". It is distributed as a tarball o
  name: decuff web MCP server
  slug: decuff-web-mcp-server
modified: '2026-12-15'
name: decuff
nav: Providers
network: true
overview: 'decuff publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Web, Tor and cloud browser API, and 1 more. Tagged areas include Company, Artificial Intelligence, LLM, Security, and Penetration Testing.


  The decuff catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  decuff''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, sandbox, support, and 33 more developer resources.'
plans:
- name: decuff Plans Pricing
  plan_count: 4
  slug: decuff-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: decuff Rate Limits
  slug: decuff-rate-limits
- limit_count: 9
  name: decuff Web Rate Limits
  slug: decuff-web-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: decuff API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: decuff-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.3
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 84.4
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: decuff Authentication
  slug: decuff-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: decuff Domain Security
  slug: decuff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: crawl-a-site
  slug: decuff-crawl-a-site
  url: https://artifacts.apis.io/decuff/skills/decuff-crawl-a-site.md
- name: research-the-web
  slug: decuff-research-the-web
  url: https://artifacts.apis.io/decuff/skills/decuff-research-the-web.md
- name: run-a-browser-task
  slug: decuff-run-a-browser-task
  url: https://artifacts.apis.io/decuff/skills/decuff-run-a-browser-task.md
slug: decuff
tags:
- Company
- Artificial Intelligence
- LLM
- Security
- Penetration Testing
- Offensive Security
- OpenAI-Compatible
website: https://decuff.ai
---
