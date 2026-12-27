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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OpenTools Agentic Access
  operation_count: 5
  slug: opentools-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- description: 'Remote, stateless, tools-only MCP server over Streamable HTTP exposing the OpenTools.js API as tools (list_sites, site_summary, list_sessions, session_verdict) for Claude Code, Cursor, ChatGPT or any '
  name: OpenTools.js MCP Server
  slug: opentools-mcp
- description: Public read endpoint documented in the OpenTools llms.txt that returns the latest stored Agent Usability Rating scan for a domain as JSON (score, level, pillar breakdown and per-check evidence), or 40
  name: AUR Scan API
  slug: aur-scan-api
- baseURL: https://api.opentools.com
  baseurl_source: declared
  description: How much of a site's traffic was AI agents, and the sessions behind the numbers.
  name: OpenTools Analytics API
  slug: opentools-analytics-api
- baseURL: https://api.opentools.com
  baseurl_source: declared
  description: The same questions as MCP tools, for an agent of your own.
  name: OpenTools MCP API
  slug: opentools-mcp-api
- baseURL: https://api.opentools.com
  baseurl_source: declared
  description: Your organization's sites.
  name: OpenTools Sites API
  slug: opentools-sites-api
- baseURL: https://api.opentools.com
  baseurl_source: declared
  description: A verdict for any visit, looked up by its session id.
  name: OpenTools Verdicts API
  slug: opentools-verdicts-api
artifact_total: 22
common:
- group: build
  href: https://artifacts.apis.io/opentools/integrations/opentools-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opentools-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/opentools/agentic-access/opentools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentools-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opentools/rate-limits/opentools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentools-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentools/plans/opentools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opentools/rules/opentools-rules.yml
  title: ''
  type: Spectral
  url: rules/opentools-rules.yml
- group: design
  href: https://artifacts.apis.io/opentools/json-ld/opentools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opentools-context.jsonld
- group: design
  href: https://artifacts.apis.io/opentools/vocabulary/opentools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentools-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opentools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opentools/data-model/opentools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentools-data-model.yml
- group: operate
  href: https://artifacts.apis.io/opentools/changelog/opentools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opentools-changelog.yml
- group: design
  href: https://artifacts.apis.io/opentools/conventions/opentools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opentools-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.opentools.com/js
- group: design
  href: https://artifacts.apis.io/opentools/lifecycle/opentools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opentools-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opentools/errors/opentools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentools/conformance/opentools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opentools/llms/opentools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentools-llms.txt
- group: build
  href: https://artifacts.apis.io/opentools/mcp/opentools-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opentools-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opentools/mcp/opentools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opentools-mcp.yml
- group: other
  href: https://artifacts.apis.io/opentools/hosts/opentools-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opentools-hosts.yml
- group: other
  href: https://artifacts.apis.io/opentools/vendors/opentools-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opentools-vendors.yml
- group: build
  href: https://artifacts.apis.io/opentools/packages/opentools-packages.yml
  title: ''
  type: SDKs
  url: packages/opentools-packages.yml
- group: build
  href: https://artifacts.apis.io/opentools/packages/opentools-packages.yml
  title: ''
  type: Packages
  url: packages/opentools-packages.yml
- group: auth
  href: https://artifacts.apis.io/opentools/authentication/opentools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentools-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://opentools.com
- group: auth
  href: https://artifacts.apis.io/opentools/security/opentools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentools-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opentools.com/js
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opentools.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opentools.com/js
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentools
- group: start
  title: ''
  type: Login
  url: https://opentools.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://opentools.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opentools.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opentools.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://js.opentools.com/releases.json
- group: operate
  title: Discord
  type: Support
  url: https://opentools.com/discord
- group: other
  title: ''
  type: X
  url: https://x.com/opentools
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opentools.com/legal/privacy
created: '2026-12-23'
description: 'OpenTools builds tools for the agentic web. Its main product is AUR, the Agent Usability Rating: a free 0-100 score of how well AI shopping agents (ChatGPT, Claude, Perplexity, Meta''s Muse, Grok) can reach a store, read its catalog and complete a purchase, with a public leaderboard, a paid Pro plan and a paid Agent Walk review. It also ships OpenTools.js, a browser script that identifies which AI agents visit a site, with a server-side REST API and a remote MCP server for reading agent-traffic analytics, sessions and per-visit verdicts, and it hosts a registry of Model Context Protocol servers. Backed by Y Combinator.'
image: https://opentools.com/opengraph-image?8a7fbc2f30b6aeb1
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: opentools-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: opentools-json-rpc-response
- name: Session
  property_count: 10
  slug: opentools-session
- name: Site
  property_count: 5
  slug: opentools-site
- name: SiteSummary
  property_count: 11
  slug: opentools-site-summary
- name: Verdict
  property_count: 6
  slug: opentools-verdict
jsonld:
- class_count: 10
  name: Opentools Context
  property_count: 38
  slug: opentools-context
layout: provider
mcp_servers:
- description: OpenTools documents a remote, stateless, tools-only MCP server at https://api.opentools.com/mcp over Streamable HTTP, exposing the OpenTools.js API as tools. It is authenticated with the same Authoriz
  name: OpenTools MCP Server
  slug: opentools
modified: '2026-12-23'
name: OpenTools
nav: Providers
network: true
overview: 'OpenTools publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, MCP API, Sites API, and 3 more. Tagged areas include AI Agents, Storefront rating, Checkout Optimization, and Agentic Commerce.


  The OpenTools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenTools'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 30 more developer resources.'
plans:
- name: OpenTools Plans Pricing
  plan_count: 2
  slug: opentools-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: OpenTools Rate Limits
  slug: opentools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OpenTools API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: opentools-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.33
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 52.9
    discoverability: 66.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenTools Authentication
  slug: opentools-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenTools Domain Security
  slug: opentools-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: opentools-agent-traffic-report
  slug: opentools-agent-traffic-report
  url: https://artifacts.apis.io/opentools/skills/opentools-agent-traffic-report.md
- name: opentools-verdict-at-checkout
  slug: opentools-verdict-at-checkout
  url: https://artifacts.apis.io/opentools/skills/opentools-verdict-at-checkout.md
slug: opentools
tags:
- AI Agents
- Storefront rating
- Checkout Optimization
- Agentic Commerce
website: https://opentools.com
---
