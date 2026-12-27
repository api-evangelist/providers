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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Security review from Model Context Protocol clients (Cursor, Claude Desktop, Windsurf, Cline). The provider-published winfunc-mcp-server runs locally over stdio or SSE and forwards explicit code conte
  name: Winfunc MCP
  slug: winfunc-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/winfunc/plans/winfunc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/winfunc-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://winfunc.trust.site/
- group: auth
  href: https://artifacts.apis.io/winfunc/security/winfunc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/winfunc-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://winfunc.com/privacy
- group: auth
  href: https://artifacts.apis.io/winfunc/security/winfunc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/winfunc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/winfunc/authentication/winfunc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/winfunc-authentication.yml
- group: agent
  href: https://artifacts.apis.io/winfunc/llms/winfunc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winfunc-llms.txt
- group: agent
  href: https://artifacts.apis.io/winfunc/mcp/winfunc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/winfunc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/winfunc/well-known/winfunc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winfunc-well-known.yml
- group: other
  href: https://artifacts.apis.io/winfunc/hosts/winfunc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/winfunc-hosts.yml
- group: build
  href: https://artifacts.apis.io/winfunc/integrations/winfunc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/winfunc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/winfunc/vendors/winfunc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/winfunc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/winfunc/security/winfunc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winfunc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://winfunc.com
- group: docs
  title: ''
  type: Documentation
  url: https://winfunc.com/docs
- group: company
  title: ''
  type: Blog
  url: https://winfunc.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://winfunc.com/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/winfunc
- group: start
  title: ''
  type: Login
  url: https://app.winfunc.com
- group: commercial
  title: ''
  type: Pricing
  url: https://winfunc.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winfunc.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winfunc.com/terms
- group: operate
  title: ''
  type: Support
  url: https://winfunc.com/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://winfunc.com/docs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://winfunc.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.winfunc.com/mcp
  - status: 401
    url: https://api.winfunc.com/mcp
  - status: 200
    url: https://winfunc.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'winfunc (operated by Stition, Inc., Y Combinator S24, formerly Asterisk) is an autonomous AI security engineering platform: SAST, SCA, IaC, secrets and container scanning, threat modeling, cloud security, hypothesis scans, validated findings and suggested fixes delivered as pull requests, plus penetration testing and red, purple and blue team engagements. Developers reach it through a GitHub App, CI integrations and Winfunc MCP, a locally run MCP server that sends code to the winfunc API for snippet, file-context and change review using an API key from the winfunc app.'
image: https://winfunc.com/og/index.png
layout: provider
mcp_servers:
- description: Winfunc MCP brings focused security review (snippet, file-context and before/after change analysis) into Model Context Protocol clients such as Cursor, Claude Desktop, Windsurf and Cline. The local se
  name: Winfunc MCP
  slug: winfunc-mcp
modified: '2026-12-24'
name: winfunc
nav: Providers
network: true
overview: 'winfunc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Security, Autonomous Pentesting, Vulnerability Management, Application Security, and SAST.


  winfunc''s developer surface includes authentication, documentation, engineering blog, pricing, support, getting-started guide, and 19 more developer resources.'
plans:
- name: winfunc Plans Pricing
  plan_count: 4
  slug: winfunc-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 32.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 81.7
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: winfunc Authentication
  slug: winfunc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: winfunc Domain Security
  slug: winfunc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: winfunc Vulnerability Disclosure
  slug: winfunc-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: winfunc Trust Center
  slug: winfunc-trust-center
  summary_line: SOC 2 Type II
slug: winfunc
tags:
- AI Security
- Autonomous Pentesting
- Vulnerability Management
- Application Security
- SAST
- Software Composition Analysis
- MCP
- Code Review
website: https://winfunc.com
---
