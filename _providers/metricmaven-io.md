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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Maven's remote Streamable HTTP MCP server. A connected AI client signs in with a Maven account (OAuth with PKCE, dynamic client registration) or a mvd_live_ API key, chooses which client workspaces it
  name: Maven MCP Server
  slug: maven-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/metricmaven-io/mcp/metricmaven-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metricmaven-io-mcp.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.metricmaven.io/blog/google-consent-mode-v2-explained
- group: commercial
  href: https://artifacts.apis.io/metricmaven-io/plans/metricmaven-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metricmaven-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/metricmaven-io/authentication/metricmaven-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metricmaven-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/metricmaven-io/scopes/metricmaven-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/metricmaven-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/metricmaven-io/llms/metricmaven-io-maven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricmaven-io-maven-llms.txt
- group: agent
  href: https://artifacts.apis.io/metricmaven-io/llms/metricmaven-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricmaven-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/metricmaven-io/well-known/metricmaven-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metricmaven-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/metricmaven-io/hosts/metricmaven-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/metricmaven-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/metricmaven-io/integrations/metricmaven-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/metricmaven-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/metricmaven-io/vendors/metricmaven-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/metricmaven-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.metricmaven.io/security
- group: company
  title: ''
  type: Website
  url: https://www.metricmaven.io/
- group: auth
  href: https://artifacts.apis.io/metricmaven-io/security/metricmaven-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metricmaven-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://mavendata.ai/docs/mcp/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://mavendata.ai/pricing.md
- group: start
  title: ''
  type: SignUp
  url: https://mavendata.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.mavendata.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.metricmaven.io/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metricmaven.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metricmaven.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://mavendata.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mavendata.ai/data-deletion
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://mavendata.ai/privacy
created: '2026-12-25'
description: 'MetricMaven is a marketing analytics firm that sets up conversion tracking, builds attribution and reporting, and monitors it daily for healthcare, B2B SaaS and agency clients. Its software, Maven (mavendata.ai), is automated client reporting for marketing agencies: a client portal per workspace, tag management with daily tracking health checks, and a remote MCP server that lets Claude, ChatGPT, Claude Code and Cursor query each client''s marketing data and build reports, decks and alerts, authorized with OAuth or a Maven API key.'
image: https://www.metricmaven.io/opengraph-image-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mavendata.ai over streamable HTTP requiring OAuth.
  name: Maven MCP server
  slug: io-metricmaven-maven
modified: '2026-12-25'
name: MetricMaven
nav: Providers
network: true
overview: 'MetricMaven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Analytics, Attribution, Conversion Tracking, and Client Reporting.


  MetricMaven''s developer surface includes getting-started guide, authentication, documentation, pricing, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: MetricMaven Plans Pricing
  plan_count: 4
  slug: metricmaven-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: MetricMaven Rate Limits
  slug: metricmaven-io-rate-limits
scopes:
- name: MetricMaven Scopes
  scope_count: 22
  slug: metricmaven-io-scopes
  summary_line: 22 scopes
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 15.1
      score: 41.1
      weight: 0.15
    base: 28.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.96
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MetricMaven Authentication
  slug: metricmaven-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MetricMaven Domain Security
  slug: metricmaven-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metricmaven-io
tags:
- Company
- Marketing Analytics
- Attribution
- Conversion Tracking
- Client Reporting
- MCP
- Agencies
website: https://www.metricmaven.io/
---
