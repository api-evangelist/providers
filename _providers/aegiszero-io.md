---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote MCP server (Streamable HTTP, no key) returning AegisZero''s dated, sourced prop-firm facts: Rules & Cost grades, all-in cost to a funded 50K account, drawdown, consistency, payout term'
  name: AegisZero MCP Server
  slug: aegiszero-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/aegiszero-io/plans/aegiszero-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aegiszero-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aegiszero-io/conventions/aegiszero-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aegiszero-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aegiszero-io/authentication/aegiszero-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aegiszero-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/aegiszero-io/lifecycle/aegiszero-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aegiszero-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aegiszero-io/conformance/aegiszero-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aegiszero-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aegiszero-io/llms/aegiszero-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aegiszero-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aegiszero-io/mcp/aegiszero-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aegiszero-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aegiszero-io/well-known/aegiszero-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aegiszero-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aegiszero-io/hosts/aegiszero-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aegiszero-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aegiszero-io/vendors/aegiszero-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aegiszero-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aegiszero-io/security/aegiszero-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aegiszero-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aegiszero.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aegiszero.io/mcp-docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aegiszero.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://aegiszero.io/contact
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@aegiszerodesk
- group: company
  title: ''
  type: Twitter
  url: https://x.com/AegisZeroDesk
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aegiszero.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://aegiszero.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://aegiszero.io/ask
created: '2026-12-24'
description: AegisZero is an independent research desk for prop-firm traders, based in Oslo, Norway. It grades futures and crypto proprietary trading firms on their own published rules -- cost to get funded, drawdown type, consistency rules, payout terms and bot, AI, copy-trading and VPN rules -- with every fact dated and sourced, and publishes the data under CC BY 4.0. Agents can query the same data through a free, read-only, no-key remote MCP server (Streamable HTTP) listed in the official MCP Registry as io.aegiszero/prop-firm-research, or download it as a JSON feed. The site is built by Webxon AS.
image: https://aegiszero.io/assets/og/index.png?v=20261204d
layout: provider
mcp_servers:
- description: Remote MCP server at aegiszero.io over streamable HTTP; 5 tools listed.
  name: AegisZero MCP server
  slug: aegiszero
modified: '2026-12-24'
name: AegisZero
nav: Providers
network: true
overview: 'AegisZero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Prop Trading, Trading, Research, and MCP.


  AegisZero''s developer surface includes authentication, documentation, support, YouTube channel, and 16 more developer resources.'
plans:
- name: AegisZero Plans Pricing
  plan_count: 1
  slug: aegiszero-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: AegisZero Rate Limits
  slug: aegiszero-io-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 13.3
      score: 25.7
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AegisZero Authentication
  slug: aegiszero-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AegisZero Domain Security
  slug: aegiszero-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aegiszero-io
tags:
- Company
- Prop Trading
- Trading
- Research
- MCP
- Financial Data
- Futures
- Cryptocurrency
- Open Data
website: https://aegiszero.io/
---
