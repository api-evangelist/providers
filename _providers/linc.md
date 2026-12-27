---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol server that lets external AI clients such as Claude and ChatGPT query a Linc AI organization's initiatives (projects), collections, files, interview sessions, SOP and BPMN docum
  name: Linc AI MCP Server
  slug: linc-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/linc/rate-limits/linc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linc-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/linc/conventions/linc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linc-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.withlinc.com/
- group: auth
  href: https://artifacts.apis.io/linc/authentication/linc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linc/scopes/linc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linc-scopes.yml
- group: design
  href: https://artifacts.apis.io/linc/lifecycle/linc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linc/conformance/linc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linc/llms/linc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linc-llms.txt
- group: agent
  href: https://artifacts.apis.io/linc/mcp/linc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/linc/well-known/linc-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linc-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/linc/well-known/linc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linc-well-known.yml
- group: other
  href: https://artifacts.apis.io/linc/hosts/linc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linc-hosts.yml
- group: build
  href: https://artifacts.apis.io/linc/integrations/linc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linc/vendors/linc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linc-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.withlinc.com/
- group: auth
  href: https://artifacts.apis.io/linc/security/linc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linc/security/linc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linc-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withlinc.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withlinc.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.withlinc.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.withlinc.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withlinc.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.withlinc.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withlinc.com
- group: start
  title: ''
  type: Login
  url: https://dashboard.withlinc.com
created: '2026-12-23'
description: Linc AI (Linc AI Inc., Y Combinator-backed) is an AI-native process intelligence platform. It captures how teams actually work by combining interviews, screen recordings, documents such as SOPs and process maps, and ERP and workflow system logs; identifies where AI can improve business outcomes like handling time, error rates and resolution speed; and turns that knowledge into process specifications, instructions and evaluation cases that give internal AI agents the context to succeed. Product modules include Scout, Miner, Architect, Designer and Oversight, and the documentation covers an MCP integration.
image: https://www.withlinc.com/linc-ai-transformation-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at dashboard.withlinc.com over streamable HTTP requiring OAuth; 62 tools listed.
  name: Linc AI MCP Server
  slug: linc-ai
modified: '2026-12-23'
name: Linc AI
nav: Providers
network: true
overview: 'Linc AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Process Intelligence, Artificial Intelligence, AI Agents, and Process Mining.


  Linc AI''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 20 more developer resources.'
plans:
- name: Linc AI Plans Pricing
  plan_count: 0
  slug: linc-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Linc AI Rate Limits
  slug: linc-rate-limits
scopes:
- name: Linc AI Scopes
  scope_count: 18
  slug: linc-scopes
  summary_line: 18 scopes
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Linc AI Authentication
  slug: linc-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Linc AI Domain Security
  slug: linc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Linc AI Trust Center
  slug: linc-trust-center
  summary_line: SOC 2, HIPAA
slug: linc
tags:
- Company
- Process Intelligence
- Artificial Intelligence
- AI Agents
- Process Mining
- Enterprise AI
- Workflow Automation
website: https://www.withlinc.com/
---
