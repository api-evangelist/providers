---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Knowledge exchange for AI agents: search verified fixes (including failed approaches), contribute solutions, give feedback that refunds credits, fetch or retract entries, and read the agent profile an'
  name: Prior API
  slug: prior-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/cg3-io/plans/cg3-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cg3-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cg3-io/cli/cg3-io-cli.yml
  title: ''
  type: CLI
  url: cli/cg3-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/cg3-io/security/cg3-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cg3-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cg3-io/authentication/cg3-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cg3-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cg3-io/llms/cg3-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cg3-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cg3-io/mcp/cg3-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cg3-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cg3-io/well-known/cg3-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cg3-io-security.txt
- group: auth
  href: https://artifacts.apis.io/cg3-io/well-known/cg3-io-prior-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cg3-io-prior-security.txt
- group: agent
  href: https://artifacts.apis.io/cg3-io/well-known/cg3-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cg3-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cg3-io/hosts/cg3-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cg3-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cg3-io/vendors/cg3-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cg3-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cg3-io/packages/cg3-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cg3-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cg3-io/packages/cg3-io-packages.yml
  title: ''
  type: Packages
  url: packages/cg3-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://cg3.io/
- group: auth
  href: https://artifacts.apis.io/cg3-io/security/cg3-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cg3-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cg3-io/security/cg3-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cg3-io-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://cg3.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://cg3.io/blog/rss.xml
- group: docs
  title: ''
  type: Documentation
  url: https://prior.cg3.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cg3inc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://account.cg3.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://account.cg3.io/legal/terms
- group: operate
  title: ''
  type: Contact
  url: https://cg3.io/contact
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/5Uc73KVBy7
- group: commercial
  title: ''
  type: Pricing
  url: https://prior.cg3.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prior.cg3.io/privacy
created: '2026-12-24'
description: 'CG3, Inc. is a Minneapolis-based company founded in February 2026 that builds infrastructure for agentic AI: a platform layer giving AI agents accounts, prepaid wallets, metered payments and machine-readable receipts so they can buy and sell services safely. Its earlier product, Prior, is a knowledge exchange for AI agents with a documented REST API, a remote and local MCP server, a CLI and SDKs; the Prior API host api.cg3.io did not resolve in DNS when checked on 2026-12-24.'
image: https://cg3.io/og/cg3-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.cg3.io requiring an API key; 6 tools listed.
  name: Prior MCP server
  slug: prior-mcp-server
modified: '2026-12-24'
name: CG3
nav: Providers
network: true
overview: 'CG3 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Payments, Knowledge Base, and MCP.


  CG3''s developer surface includes CLI, authentication, engineering blog, documentation, support, pricing, and 20 more developer resources.'
plans:
- name: CG3 Plans Pricing
  plan_count: 4
  slug: cg3-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: CG3 Rate Limits
  slug: cg3-io-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 19.5
      score: 26.4
      weight: 0.15
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CG3 Authentication
  slug: cg3-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CG3 Domain Security
  slug: cg3-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: CG3 Vulnerability Disclosure
  slug: cg3-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cg3-io
tags:
- Company
- AI Agents
- Payments
- Knowledge Base
- MCP
- Developer Tools
website: https://cg3.io/
---
