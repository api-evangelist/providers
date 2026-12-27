---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Unstuck Agentic Access
  operation_count: 4
  slug: unstuckapi-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://unstuckapi.com
  baseurl_source: declared
  description: The Balance API from Unstuck, for balance.
  name: Unstuck Balance API
  slug: unstuckapi-com-balance-api
- baseURL: https://unstuckapi.com
  baseurl_source: declared
  description: The Checkout API from Unstuck, for checkout.
  name: Unstuck Checkout API
  slug: unstuckapi-com-checkout-api
- baseURL: https://unstuckapi.com
  baseurl_source: declared
  description: The Tools API from Unstuck, for tools.
  name: Unstuck Tools API
  slug: unstuckapi-com-tools-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/unstuckapi-com/capabilities/unstuckapi-com-capability-edges.yml
  title: Unstuck Business Capability Map
  type: CapabilityMap
  url: capabilities/unstuckapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unstuckapi-com/agentic-access/unstuckapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unstuckapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/unstuckapi-com/plans/unstuckapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unstuckapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unstuckapi-com/rules/unstuckapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unstuckapi-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/unstuckapi-com/changelog/unstuckapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unstuckapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/unstuckapi-com/authentication/unstuckapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unstuckapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/unstuckapi-com/errors/unstuckapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unstuckapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unstuckapi-com/conformance/unstuckapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unstuckapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unstuckapi-com/llms/unstuckapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unstuckapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/unstuckapi-com/mcp/unstuckapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unstuckapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unstuckapi-com/well-known/unstuckapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unstuckapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unstuckapi-com/hosts/unstuckapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unstuckapi-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://unstuckapi.com/status
- group: start
  title: ''
  type: GettingStarted
  url: https://unstuckapi.com/tools/domain_info
- group: docs
  title: ''
  type: APIReference
  url: https://unstuckapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/unstuckapi-com/security/unstuckapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unstuckapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unstuckapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://unstuckapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://unstuckapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unstuckapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unstuckapi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://unstuckapi.com/about
created: '2026-11-27'
description: Unstuck provides AI agents with pay‑per‑call tools to gather leads, verify emails, read web pages and extract data. Built by Brian in Texas, the platform offers a suite of utilities such as lead generation, email verification, keyword volume, and document parsing, all billed per successful call with refunds for unused credit. It aims to simplify data acquisition for AI workflows without requiring multiple API keys or subscriptions.
layout: provider
mcp_servers:
- description: Remote MCP server at unstuckapi.com.
  name: Unstuck MCP Server
  slug: unstuckapi-com-mcp-yml
modified: '2026-11-27'
name: Unstuck
nav: Providers
network: true
overview: 'Unstuck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Balance API, Checkout API, and Tools API. Tagged areas include Lead Generation, AI Agents, Data API, Pay-per-call, and Market Research.


  The Unstuck catalog on APIs.io includes 1 Spectral governance ruleset.


  Unstuck''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, support, and 15 more developer resources.'
plans:
- name: Unstuck Plans Pricing
  plan_count: 1
  slug: unstuckapi-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Unstuck API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: unstuckapi-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unstuck Authentication
  slug: unstuckapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Unstuck Domain Security
  slug: unstuckapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unstuckapi-com
tags:
- Lead Generation
- AI Agents
- Data API
- Pay-per-call
- Market Research
- SEC Data
website: https://unstuckapi.com/
---
