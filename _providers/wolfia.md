---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server that connects Claude, ChatGPT, Claude Code, Cursor and other MCP clients to a Wolfia workspace. Tools run as the signed-in user with their Wolfia role and answer security ques
  name: Wolfia MCP Server
  slug: wolfia-mcp-server
artifact_total: 9
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wolfia.com&quot;,&quot;NEXT_PUBLIC_FRONTEND_URL&quot;:&quot;https://wolfia.com&quot;}
- group: agent
  href: https://artifacts.apis.io/wolfia/mcp/wolfia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wolfia-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/wolfia/plans/wolfia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wolfia-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.wolfia.com/
- group: auth
  href: https://artifacts.apis.io/wolfia/authentication/wolfia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wolfia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wolfia/scopes/wolfia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wolfia-scopes.yml
- group: design
  href: https://artifacts.apis.io/wolfia/lifecycle/wolfia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wolfia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wolfia/conformance/wolfia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wolfia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wolfia/llms/wolfia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wolfia-llms.txt
- group: auth
  href: https://artifacts.apis.io/wolfia/well-known/wolfia-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wolfia-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/wolfia/well-known/wolfia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wolfia-security.txt
- group: agent
  href: https://artifacts.apis.io/wolfia/well-known/wolfia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wolfia-well-known.yml
- group: other
  href: https://artifacts.apis.io/wolfia/hosts/wolfia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wolfia-hosts.yml
- group: build
  href: https://artifacts.apis.io/wolfia/integrations/wolfia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wolfia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wolfia/vendors/wolfia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wolfia-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wolfia.com
- group: auth
  href: https://artifacts.apis.io/wolfia/security/wolfia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wolfia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wolfia/security/wolfia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wolfia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wolfia/security/wolfia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wolfia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wolfia.com
- group: docs
  title: ''
  type: Documentation
  url: https://wolfia.com/docs
- group: company
  title: ''
  type: Blog
  url: https://wolfia.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://wolfia.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://wolfia.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://wolfia.com/auth/login
- group: operate
  title: ''
  type: Support
  url: https://wolfia.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wolfia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wolfia.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wolfia-app
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.wolfia.com/?tab=subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wolfia.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://wolfia.com/security
created: '2026-12-24'
description: Wolfia provides an AI‑driven agent that answers security questionnaires, RFPs, buyer‑portal requests and contract review tasks using a company’s own policy documents and certifications. The service supplies cited answers, flags uncited claims, and powers a trust center that publishes certifications and automates NDA collection. It is targeted at GRC, legal, customer‑trust and sales‑engineering teams at software firms that sell to enterprises.
image: https://wolfia.com/images/og/social-cards/pages/home.jpg
layout: provider
mcp_servers:
- description: Wolfia's hosted remote MCP server. Claude (connector), ChatGPT (custom MCP plugin), Claude Code, Claude Desktop, Cursor and other MCP clients connect to it; every tool runs as the signed-in Wolfia use
  name: Wolfia MCP Server
  slug: wolfia-mcp-server
modified: '2026-12-24'
name: Wolfia
nav: Providers
network: true
overview: 'Wolfia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security Questionnaires, Contract Review, Trust Center, GRC, and Artificial Intelligence.


  Wolfia''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Wolfia Plans Pricing
  plan_count: 1
  slug: wolfia-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Wolfia Rate Limits
  slug: wolfia-rate-limits
scopes:
- name: Wolfia Scopes
  scope_count: 2
  slug: wolfia-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.34
      facet: regulatory
      mean: 15.1
      score: 50.7
      weight: 0.15
    base: 35.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wolfia Authentication
  slug: wolfia-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wolfia Domain Security
  slug: wolfia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wolfia Vulnerability Disclosure
  slug: wolfia-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Wolfia Trust Center
  slug: wolfia-trust-center
  summary_line: SOC 2
slug: wolfia
tags:
- Security Questionnaires
- Contract Review
- Trust Center
- GRC
- Artificial Intelligence
- MCP
- Compliance
website: https://wolfia.com
---
