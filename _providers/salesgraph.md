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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://salesgraph.com/api/v1
  baseurl_source: declared
  description: The org audit shortcut.
  name: Salesgraph Audit API
  slug: salesgraph-audit-api
- baseURL: https://salesgraph.com/api/v1
  baseurl_source: declared
  description: The command catalog and synchronous/asynchronous command execution.
  name: Salesgraph Commands API
  slug: salesgraph-commands-api
- baseURL: https://salesgraph.com/api/v1
  baseurl_source: declared
  description: Polling asynchronous audit runs.
  name: Salesgraph Runs API
  slug: salesgraph-runs-api
- baseURL: https://salesgraph.com/api/v1
  baseurl_source: declared
  description: The Opportunity Management System — query the organization's own visible sales objects, traverse their relationships, inspect where each value came from, and manage continuous, cost-capped research wa
  name: Salesgraph OMS API
  slug: salesgraph-oms-api
- baseURL: https://salesgraph.com/api
  baseurl_source: declared
  description: A public, unauthenticated JSON status endpoint at /api/status carrying the platform headline, overall status, active incident count, a seven-component health array with per-component lastCheckedAt tim
  name: Salesgraph Status API
  slug: salesgraph-status-api
- description: The remote MCP streamable-HTTP server at salesgraph.com/api/mcp, authenticated with an sg_live_ API key. It exposes 19 documented tools across three families — GTM commands (research, competitors, gtm
  name: Salesgraph MCP Server
  slug: salesgraph-mcp-server
artifact_total: 21
collections:
- collection_type: open
  name: Salesgraph REST Audit API
  slug: open-salesgraph-audit-api
- collection_type: open
  name: Salesgraph REST Audit Commands API
  slug: open-salesgraph-commands-api
- collection_type: open
  name: Salesgraph REST OMS API
  slug: open-salesgraph-oms-api
- collection_type: open
  name: Salesgraph REST Audit Runs API
  slug: open-salesgraph-runs-api
- collection_type: open
  name: Salesgraph Platform Status API
  slug: open-salesgraph-status-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.salesgraph.com/
- group: other
  href: https://artifacts.apis.io/salesgraph/overlays/salesgraph-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salesgraph-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/salesgraph/security/salesgraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesgraph-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.salesgraph.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salesgraph.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.salesgraph.com/reference/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salesgraph.com/quickstart
- group: auth
  href: https://artifacts.apis.io/salesgraph/authentication/salesgraph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesgraph-authentication.yml
- group: agent
  href: https://artifacts.apis.io/salesgraph/mcp/salesgraph-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesgraph-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salesgraph/llms/salesgraph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesgraph-llms.txt
- group: agent
  href: https://artifacts.apis.io/salesgraph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salesgraph/errors/salesgraph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesgraph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesgraph/conventions/salesgraph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salesgraph-conventions.yml
- group: design
  href: https://artifacts.apis.io/salesgraph/lifecycle/salesgraph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesgraph-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salesgraph/conformance/salesgraph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesgraph-conformance.yml
- group: design
  href: https://artifacts.apis.io/salesgraph/data-model/salesgraph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesgraph-data-model.yml
- group: operate
  href: https://artifacts.apis.io/salesgraph/changelog/salesgraph-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salesgraph-changelog.yml
- group: operate
  title: ''
  type: Support
  url: https://salesgraph.com/support
- group: company
  title: ''
  type: Blog
  url: https://salesgraph.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salesgraph.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salesgraph.com/privacy
- group: build
  href: https://artifacts.apis.io/salesgraph/mcp/salesgraph-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/salesgraph-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/salesgraph/a2a/salesgraph-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/salesgraph-a2a.yml
- group: agent
  href: https://artifacts.apis.io/salesgraph/well-known/salesgraph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesgraph-well-known.yml
- group: design
  href: https://artifacts.apis.io/salesgraph/conventions/salesgraph-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/salesgraph-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://salesgraph.com/status
- group: operate
  href: https://artifacts.apis.io/salesgraph/rate-limits/salesgraph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesgraph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesgraph/plans/salesgraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesgraph-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/salesgraph/packages/salesgraph-packages.yml
  title: ''
  type: Packages
  url: packages/salesgraph-packages.yml
- group: start
  title: ''
  type: Login
  url: https://salesgraph.com/login
- group: operate
  title: ''
  type: Contact
  url: mailto:support@salesgraph.com
- group: commercial
  href: https://artifacts.apis.io/salesgraph/terms/salesgraph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salesgraph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salesgraph/privacy/salesgraph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesgraph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salesgraph/eligibility/salesgraph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salesgraph-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/salesgraph/data-license/salesgraph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salesgraph-data-license.yml
created: '2026-07-17'
description: 'Salesgraph is a Y Combinator-backed revenue automation platform that uses proactive AI agents to accelerate enterprise sales cycles — automating pre-call research, discovery analysis, follow-up communications, and collateral generation (business cases, mutual action plans, ROI calculators) from a shared organizational context graph. Beyond the product, Salesgraph ships a developer surface: a published MCP (Model Context Protocol) streamable-HTTP server at salesgraph.com/api/mcp and an equivalent REST API under /api/v1, both API-key authenticated, exposing 19 tools across GTM research and audit commands (research, competitors, gtm_audit, org_audit) that return cited markdown, and an OMS (Opportunity Management System) family that returns JSON — searching, traversing and tracing the provenance of the organization''s own Accounts and Opportunities, and putting cost-capped continuous research watches on them. OMS write intent always routes through a human approval request rather
  than a direct write. It also serves an A2A agent card and a packaged Agent Skill from its docs host, and a public unauthenticated status API. It integrates with Salesforce, HubSpot, Attio, Outreach, Salesloft, Gong, and others, targeting mid-market and enterprise revenue teams in dev tools, SaaS, and cybersecurity.'
image: https://salesgraph.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at salesgraph.com over HTTP; 19 tools listed.
  name: Salesgraph MCP Server
  slug: salesgraph
modified: '2026-08-13'
name: Salesgraph
nav: Providers
network: true
overview: 'Salesgraph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audit API, Commands API, Runs API, and 3 more. Tagged areas include Company, Sales, Revenue Automation, Go-To-Market, and AI Agents.


  The Salesgraph catalog on APIs.io includes 1 Spectral governance ruleset.


  Salesgraph''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 28 more developer resources.'
plans:
- name: Salesgraph Plans Pricing
  plan_count: 0
  slug: salesgraph-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Salesgraph Rate Limits
  slug: salesgraph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Salesgraph API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 3
  slug: salesgraph-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.77
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 26.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salesgraph/salesgraph-2026-09-02T154323.png
security:
- kind: authentication
  name: Salesgraph Authentication
  slug: salesgraph-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Salesgraph Domain Security
  slug: salesgraph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Run a GTM audit of a prospect and poll for the result
  slug: salesgraph-gtm-audit
  url: https://artifacts.apis.io/salesgraph/skills/salesgraph-gtm-audit.md
- name: Query the OMS graph and set up a continuous research watch
  slug: salesgraph-oms-watch
  url: https://artifacts.apis.io/salesgraph/skills/salesgraph-oms-watch.md
- name: Salesgraph
  slug: salesgraph-published-skill
  url: https://artifacts.apis.io/salesgraph/skills/salesgraph-published-skill.md
- name: Research a company and map its competitors
  slug: salesgraph-research-competitors
  url: https://artifacts.apis.io/salesgraph/skills/salesgraph-research-competitors.md
slug: salesgraph
tags:
- Company
- Sales
- Revenue Automation
- Go-To-Market
- AI Agents
- MCP
- Sales Intelligence
- Competitive Intelligence
- Research
- Enterprise Sales
- A2A
website: https://www.salesgraph.com/
---
