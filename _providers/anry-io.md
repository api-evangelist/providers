---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP, stateless) giving an AI agent read access to a site''s priced opportunities, revenue leaks, dated reports, session and heatmap evidence, paid-media spend and '
  name: Anry MCP Server
  slug: anry-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/anry-io/rate-limits/anry-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anry-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anry-io/plans/anry-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anry-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anry-io/conventions/anry-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anry-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anry-io/security/anry-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/anry-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anry-io/authentication/anry-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anry-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/anry-io/conformance/anry-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anry-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anry-io/llms/anry-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anry-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/anry-io/mcp/anry-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anry-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anry-io/well-known/anry-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anry-io-security.txt
- group: agent
  href: https://artifacts.apis.io/anry-io/well-known/anry-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anry-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/anry-io/hosts/anry-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/anry-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/anry-io/integrations/anry-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/anry-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anry-io/vendors/anry-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/anry-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anry-io/security/anry-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anry-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anry-io/security/anry-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anry-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anry.io/
- group: docs
  title: ''
  type: Documentation
  url: https://anry.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://anry.io/docs
- group: company
  title: ''
  type: Blog
  url: https://anry.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://anry.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anry.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anry.io/terms
- group: start
  title: ''
  type: Login
  url: https://app.anry.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.anry.io/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anryio/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://anry.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://anry.io/sub-processors
- group: other
  title: ''
  type: DataResidency
  url: https://anry.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://anry.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://anry.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.anry.io/mcp
  - status: 401
    url: https://api.anry.io/mcp
  - status: 200
    url: https://anry.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Anry (operated by Flowganise Pty Ltd, Sydney; previously called Flowganise) is an AI marketing analytics tool for ecommerce and marketing teams and agencies. It reads a business's AI-assistant answers, Google search, ad accounts and website behaviour together, prices where sales are lost, and hands the fix to the team's own agent through a hosted remote MCP server (OAuth 2.1, streamable HTTP) that works in Claude, ChatGPT, Claude Code, Codex, Cursor and VS Code. It connects to Shopify, WordPress/WooCommerce, PrestaShop and BigCommerce stores and reads Meta, Google, TikTok, Reddit, LinkedIn, X and Snapchat ads. It reads stores and ad accounts and never changes them.
image: https://anry.io/opengraph-image
layout: provider
mcp_servers:
- description: 'Anry''s hosted remote MCP server: read access to a site''s opportunities, dated reports, session/heatmap evidence, paid-media spend, AI-answer visibility and Google search data, plus a few writes that s'
  name: Anry MCP Server
  slug: anry-mcp-server
modified: '2026-12-24'
name: Anry
nav: Providers
network: true
overview: 'Anry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Analytics, E-Commerce, Conversion Rate Optimization, and Session Replay.


  Anry''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Anry Plans Pricing
  plan_count: 4
  slug: anry-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Anry Rate Limits
  slug: anry-io-rate-limits
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.33
      facet: regulatory
      mean: 15.1
      score: 50.6
      weight: 0.15
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Anry Authentication
  slug: anry-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Anry Domain Security
  slug: anry-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anry Vulnerability Disclosure
  slug: anry-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: anry-io
tags:
- Company
- Marketing Analytics
- E-Commerce
- Conversion Rate Optimization
- Session Replay
- Advertising
- Generative Engine Optimization
- MCP
- AI Agents
website: https://anry.io/
---
