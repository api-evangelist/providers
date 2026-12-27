---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) for building MCP servers and MCP apps with Satsuma Platform: inspect apps and releases, deploy or roll back versions, manage environment configuration, monit'
  name: Satsuma Platform MCP Server
  slug: satsuma-platform-mcp
- description: Public, unauthenticated MCP server on the Satsuma documentation site providing search and retrieval over the Satsuma.ai docs, plus a documentation feedback tool.
  name: Satsuma Documentation MCP Server
  slug: satsuma-docs-mcp
- description: Same-origin JSON API behind Auto WebMCP by Satsuma.ai, which scans a website, generates a WebMCP tools module for it and returns generation status, the generated tool list, per-tool schemas, a coding-
  name: Auto WebMCP HTTP API
  slug: auto-webmcp-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/satsuma-ai/rate-limits/satsuma-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/satsuma-ai-rate-limits.yml
- group: auth
  title: ''
  type: Compliance
  url: https://satsuma.ai/trust
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/security/satsuma-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/satsuma-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/security/satsuma-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/satsuma-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/authentication/satsuma-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/satsuma-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/scopes/satsuma-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/satsuma-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.satsuma.ai/
- group: design
  href: https://artifacts.apis.io/satsuma-ai/lifecycle/satsuma-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/satsuma-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/satsuma-ai/llms/satsuma-ai-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satsuma-ai-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/satsuma-ai/llms/satsuma-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satsuma-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/satsuma-ai/a2a/satsuma-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/satsuma-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/satsuma-ai/mcp/satsuma-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/satsuma-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/well-known/satsuma-ai-external-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satsuma-ai-external-security.txt
- group: agent
  href: https://artifacts.apis.io/satsuma-ai/well-known/satsuma-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satsuma-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/satsuma-ai/hosts/satsuma-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/satsuma-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/satsuma-ai/integrations/satsuma-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/satsuma-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/satsuma-ai/vendors/satsuma-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/satsuma-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/security/satsuma-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/satsuma-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satsuma-ai/security/satsuma-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satsuma-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satsuma.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.satsuma.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/satsuma-ai
- group: company
  title: ''
  type: Blog
  url: https://satsuma.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://external.support.satsuma.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satsuma.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satsuma.ai/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://platform.satsuma.ai/
- group: operate
  title: ''
  type: Contact
  url: https://satsuma.ai/contact
- group: operate
  title: ''
  type: IncidentNotification
  url: https://satsuma.ai/trust
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://satsuma.ai/privacy-policy
created: '2026-12-24'
description: Satsuma AI, Inc. (founded 2024, New York) builds and operates branded MCP Servers and MCP Apps for enterprise companies, generating them from a customer's existing REST or GraphQL APIs and publishing them to ChatGPT, Claude, Gemini, Copilot, Grok and Perplexity, with a Control Center for analytics, observability and governance. It runs a hosted, OAuth-protected Satsuma Platform MCP server for building, deploying and monitoring those apps from an agent, a public documentation MCP server, WebMCP tools on its own site, and the Auto WebMCP generator. The record arrived from the MCP registry named MealMe; Satsuma's own support portal runs on the mealme.atlassian.net Jira Service Management tenant.
image: https://satsuma.ai/assets/og-home.png?v=20260921a
layout: provider
mcp_servers:
- description: Remote MCP server at satsuma-mcp.platform.satsuma.ai over streamable HTTP requiring OAuth; 5 tools listed.
  name: Satsuma AI MCP Server
  slug: io-github-satsuma-ai-satsuma-platform
modified: '2026-12-24'
name: Satsuma AI
nav: Providers
network: true
overview: 'Satsuma AI is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, MCP apps, AI Agents, and WebMCP.


  Satsuma AI''s developer surface includes authentication, documentation, engineering blog, support, and 26 more developer resources.'
plans:
- name: Satsuma AI Plans Pricing
  plan_count: 0
  slug: satsuma-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Satsuma AI Rate Limits
  slug: satsuma-ai-rate-limits
scopes:
- name: Satsuma AI Scopes
  scope_count: 2
  slug: satsuma-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    base: 30.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 90.0
    operational_transparency: 47.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Satsuma AI Authentication
  slug: satsuma-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Satsuma AI Domain Security
  slug: satsuma-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Satsuma AI Vulnerability Disclosure
  slug: satsuma-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Satsuma AI Trust Center
  slug: satsuma-ai-trust-center
  summary_line: SOC 2 Type II
slug: satsuma-ai
tags:
- Company
- MCP
- MCP apps
- AI Agents
- WebMCP
- Connectors
- Developer Tools
website: https://satsuma.ai/
---
