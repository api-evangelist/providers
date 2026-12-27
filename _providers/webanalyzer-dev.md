---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: WebAnalyzer Agentic Access
  operation_count: 7
  slug: webanalyzer-dev-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://webanalyzer.dev
  baseurl_source: declared
  description: The Analyses API from WebAnalyzer, for analyses.
  name: WebAnalyzer Analyses API
  slug: webanalyzer-dev-analyses-api
- baseURL: https://webanalyzer.dev
  baseurl_source: declared
  description: The Analyze API from WebAnalyzer, for analyze.
  name: WebAnalyzer Analyze API
  slug: webanalyzer-dev-analyze-api
- baseURL: https://webanalyzer.dev
  baseurl_source: declared
  description: The Leaderboard API from WebAnalyzer, for leaderboard.
  name: WebAnalyzer Leaderboard API
  slug: webanalyzer-dev-leaderboard-api
- baseURL: https://webanalyzer.dev
  baseurl_source: declared
  description: The sandbox API from WebAnalyzer, for sandbox.
  name: WebAnalyzer Sandbox API
  slug: webanalyzer-dev-sandbox-api
- baseURL: https://webanalyzer.dev
  baseurl_source: declared
  description: The WebAnalyzer API API from WebAnalyzer, for webanalyzer api.
  name: WebAnalyzer WebAnalyzer API
  slug: webanalyzer-dev-webanalyzer-api-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/webanalyzer-dev/agentic-access/webanalyzer-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webanalyzer-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/webanalyzer-dev/plans/webanalyzer-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webanalyzer-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/rules/webanalyzer-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/webanalyzer-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/json-ld/webanalyzer-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webanalyzer-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/vocabulary/webanalyzer-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webanalyzer-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/data-model/webanalyzer-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webanalyzer-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/webanalyzer-dev/cli/webanalyzer-dev-cli.yml
  title: ''
  type: CLI
  url: cli/webanalyzer-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/conventions/webanalyzer-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/webanalyzer-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/conventions/webanalyzer-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webanalyzer-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/webanalyzer-dev/security/webanalyzer-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/webanalyzer-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/errors/webanalyzer-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webanalyzer-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webanalyzer-dev/conformance/webanalyzer-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webanalyzer-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webanalyzer-dev/llms/webanalyzer-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webanalyzer-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/webanalyzer-dev/a2a/webanalyzer-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/webanalyzer-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/webanalyzer-dev/mcp/webanalyzer-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webanalyzer-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/webanalyzer-dev/well-known/webanalyzer-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webanalyzer-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/webanalyzer-dev/well-known/webanalyzer-dev-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webanalyzer-dev-sandbox-security.txt
- group: agent
  href: https://artifacts.apis.io/webanalyzer-dev/well-known/webanalyzer-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webanalyzer-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/webanalyzer-dev/hosts/webanalyzer-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webanalyzer-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/webanalyzer-dev/vendors/webanalyzer-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webanalyzer-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/webanalyzer-dev/packages/webanalyzer-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/webanalyzer-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/webanalyzer-dev/packages/webanalyzer-dev-packages.yml
  title: ''
  type: Packages
  url: packages/webanalyzer-dev-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webanalyzer.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://webanalyzer.dev/pricing.md
- group: company
  title: ''
  type: Blog
  url: https://webanalyzer.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://webanalyzer.dev/developers
- group: auth
  href: https://artifacts.apis.io/webanalyzer-dev/authentication/webanalyzer-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webanalyzer-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webanalyzer-dev/security/webanalyzer-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webanalyzer-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webanalyzer-dev/security/webanalyzer-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webanalyzer-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webanalyzer.dev/
created: '2026-11-28'
description: WebAnalyzer provides a free online tool that analyzes any public website or web page across eight dimensions, including SEO, performance, accessibility, AI readiness, UI/UX, security, code quality, and data tracking. Users can paste a URL and receive an instant score out of 100, with detailed diagnostics and recommendations, without requiring signup. The service aims to help site owners improve visibility, speed, compliance, and overall quality, offering up to three free analyses per day and optional email reports for deeper insights.
image: https://webanalyzer.dev/en/opengraph-image?d05d2359c5954602
json_schemas:
- name: AnalysisJob
  property_count: 6
  slug: webanalyzer-dev-analysis-job
- name: AnalysisSummary
  property_count: 10
  slug: webanalyzer-dev-analysis-summary
- name: LeaderboardEntry
  property_count: 4
  slug: webanalyzer-dev-leaderboard-entry
jsonld:
- class_count: 6
  name: Webanalyzer Dev Context
  property_count: 22
  slug: webanalyzer-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at webanalyzer.dev.
  name: WebAnalyzer MCP Server
  slug: webanalyzer-dev-mcp-yml
modified: '2026-11-28'
name: WebAnalyzer
nav: Providers
network: true
overview: 'WebAnalyzer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analyses API, Analyze API, Leaderboard API, and 2 more. Tagged areas include Web Analytics, SEO, Performance, Accessibility, and AI Readiness.


  The WebAnalyzer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WebAnalyzer''s developer surface includes CLI, pricing, engineering blog, API reference, authentication, and 25 more developer resources.'
plans:
- name: WebAnalyzer Plans Pricing
  plan_count: 1
  slug: webanalyzer-dev-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: WebAnalyzer API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: webanalyzer-dev-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.6
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WebAnalyzer Authentication
  slug: webanalyzer-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WebAnalyzer Domain Security
  slug: webanalyzer-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: WebAnalyzer Vulnerability Disclosure
  slug: webanalyzer-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: webanalyzer-dev
tags:
- Web Analytics
- SEO
- Performance
- Accessibility
- AI Readiness
website: https://webanalyzer.dev/
---
