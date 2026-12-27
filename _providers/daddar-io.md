---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A self-hosted Model Context Protocol server that exposes the WHMCS external API (clients, invoices, orders, services, tickets, quotes, domains, products, affiliates, projects and system data) as MCP t
  name: WHMCS MCP Server
  slug: whmcs-mcp-server
artifact_total: 8
asyncapis:
- description: ''
  name: Daddar Io Webhook Push
  slug: daddar-io-webhook-push
common:
- group: operate
  href: https://artifacts.apis.io/daddar-io/rate-limits/daddar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daddar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daddar-io/plans/daddar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daddar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/daddar-io/asyncapi/daddar-io-webhook-push.yml
  title: ''
  type: Webhooks
  url: asyncapi/daddar-io-webhook-push.yml
- group: build
  href: https://artifacts.apis.io/daddar-io/cli/daddar-io-cli.yml
  title: ''
  type: CLI
  url: cli/daddar-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/daddar-io/changelog/daddar-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daddar-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/daddar-io/conventions/daddar-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/daddar-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/daddar-io/conventions/daddar-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daddar-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/daddar-io/sandbox/daddar-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/daddar-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/daddar-io/authentication/daddar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daddar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daddar-io/scopes/daddar-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daddar-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://daddar.io/whmcs-mcp/changelog
- group: design
  href: https://artifacts.apis.io/daddar-io/lifecycle/daddar-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daddar-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daddar-io/conformance/daddar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daddar-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daddar-io/mcp/daddar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/daddar-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/daddar-io/hosts/daddar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/daddar-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/daddar-io/integrations/daddar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/daddar-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/daddar-io/packages/daddar-io-packages.yml
  title: ''
  type: SDKs
  url: packages/daddar-io-packages.yml
- group: build
  href: https://artifacts.apis.io/daddar-io/packages/daddar-io-packages.yml
  title: ''
  type: Packages
  url: packages/daddar-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/daddar-io/security/daddar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daddar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daddar.io/
- group: docs
  title: ''
  type: Documentation
  url: https://daddar.io/whmcs-mcp/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://daddar.io/whmcs-mcp/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daddariotech
- group: commercial
  title: ''
  type: Pricing
  url: https://daddar.io/whmcs-mcp
- group: start
  title: ''
  type: Login
  url: https://daddar.io/clientarea.php
- group: start
  title: ''
  type: SignUp
  url: https://daddar.io/domains/register
- group: operate
  title: ''
  type: Support
  url: https://daddar.io/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://daddar.io/knowledgebase
- group: company
  title: ''
  type: Blog
  url: https://daddar.io/announcements
- group: operate
  title: ''
  type: StatusPage
  url: https://daddar.io/network-status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daddar.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daddar.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://daddar.io/privacy-policy
created: '2026-12-24'
description: Daddario Tech Solutions (DTS, daddar.io) is a Canadian provider of WordPress web hosting, domain registration and transfer, and business email (Pro Email and managed Google Workspace). Its developer-facing product is WHMCS MCP Server, a proprietary, self-hosted Model Context Protocol server, shipped as a Docker image and a standalone Linux binary, that connects Claude, ChatGPT, Cursor and other MCP clients to a live WHMCS billing install with OAuth 2.0 or scoped bearer-token auth, dryRun safety mode, webhook push and Prometheus observability.
image: https://daddar.io/templates/dts/img/favicon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP requiring OAuth; 106 tools listed.
  name: WHMCS MCP Server
  slug: io-github-daddariotech-whmcs-mcp
modified: '2026-12-24'
name: Daddario Tech Solutions
nav: Providers
network: true
overview: 'Daddario Tech Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, WHMCS, Web Hosting, and Domains.


  The Daddario Tech Solutions catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Daddario Tech Solutions'' developer surface includes CLI, changelog, sandbox, authentication, documentation, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Daddario Tech Solutions Plans Pricing
  plan_count: 4
  slug: daddar-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Daddario Tech Solutions Rate Limits
  slug: daddar-io-rate-limits
scopes:
- name: Daddario Tech Solutions Scopes
  scope_count: 2
  slug: daddar-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 48.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 56.7
    operational_transparency: 66.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Daddario Tech Solutions Authentication
  slug: daddar-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Daddario Tech Solutions Domain Security
  slug: daddar-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: daddar-io
tags:
- Company
- MCP
- WHMCS
- Web Hosting
- Domains
- Email
- Billing
- AI Agents
website: https://daddar.io/
---
