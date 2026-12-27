---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP (Model Context Protocol) server for Agent Jesse, Floworks' AI lead research agent, so coding agents such as Claude Code or Codex can run company and people lead searches on the account's Ag
  name: Agent Jesse MCP Server
  slug: agent-jesse-mcp-server
- description: 'REST API behind Agent Jesse lead searches. Floworks docs list it as "API reference (soon)" / "REST API: docs coming soon", and they publish no reference or contract. The n8n template the docs link to '
  name: Agent Jesse API
  slug: agent-jesse-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/floworks/plans/floworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floworks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/floworks/conventions/floworks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/floworks-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.floworks.ai/compliance
- group: auth
  href: https://artifacts.apis.io/floworks/authentication/floworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/floworks-authentication.yml
- group: design
  href: https://artifacts.apis.io/floworks/lifecycle/floworks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/floworks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/floworks/errors/floworks-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/floworks-error-codes.yml
- group: design
  href: https://artifacts.apis.io/floworks/conformance/floworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/floworks/llms/floworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floworks-llms.txt
- group: agent
  href: https://artifacts.apis.io/floworks/mcp/floworks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/floworks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/floworks/well-known/floworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/floworks/hosts/floworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/floworks-hosts.yml
- group: build
  href: https://artifacts.apis.io/floworks/integrations/floworks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/floworks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/floworks/vendors/floworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/floworks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/floworks/security/floworks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/floworks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/floworks/security/floworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.floworks.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.floworks.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.floworks.ai/jesse
- group: company
  title: ''
  type: Blog
  url: https://blog.floworks.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.floworks.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.floworks.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.floworks.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.floworks.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.floworks.ai/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/floworksai
coverage:
  checked: '2026-12-16'
  detail: Floworks documents only the Agent Jesse remote MCP server, whose initialize and tools/list return 401 without a jsk_prod_ key, and lists its REST API as "API reference (soon)"; no OpenAPI, AsyncAPI or GraphQL contract is served on floworks.ai, docs.floworks.ai or the agentjesse backends.
  evidence:
  - status: 200
    url: https://docs.floworks.ai/jesse
  - status: 401
    url: https://agentjessemcp-backend.floworks.ai/mcp
  - status: 404
    url: https://agentjesse-backend.floworks.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: 'Floworks AI (floworks.ai) is a Y Combinator-backed company that deploys autonomous AI sales agents for B2B outreach: Jesse researches and scores prospects from the web and a large contact database using intent data, Alisha writes hyper-personalized cold emails and LinkedIn DMs, Linda automates LinkedIn outreach, and Sam is an AI voice agent that answers inbound calls, qualifies leads and books appointments. Its developer documentation covers connecting Agent Jesse to AI clients through MCP and to n8n workflows.'
examples:
- key_count: 2
  name: Floworks AI Agent Jesse N8N Workflow
  slug: floworks-agent-jesse-n8n-workflow
image: https://www.floworks.ai/images/untitled-20design-20-2815-29.png
layout: provider
mcp_servers:
- description: Remote MCP server for Agent Jesse, Floworks' AI lead research agent. Coding agents (Claude Code, Codex, Cursor, Gemini CLI) run company and people lead searches on the account's Agent Jesse credits; e
  name: Agent Jesse MCP Server
  slug: agent-jesse-mcp-server
modified: '2026-12-16'
name: Floworks AI
nav: Providers
network: true
overview: 'Floworks AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Sales, and Sales Automation.


  Floworks AI''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Floworks AI Plans Pricing
  plan_count: 3
  slug: floworks-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Floworks AI Rate Limits
  slug: floworks-rate-limits
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 34.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.9
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Floworks AI Authentication
  slug: floworks-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Floworks AI Domain Security
  slug: floworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Floworks AI Trust Center
  slug: floworks-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: floworks
tags:
- Company
- Artificial Intelligence
- AI Agents
- Sales
- Sales Automation
- Lead Generation
- Email Outreach
- B2B
- MCP
website: https://www.floworks.ai/
---
