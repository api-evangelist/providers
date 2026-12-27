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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: BuySense Agentic Access
  operation_count: 6
  slug: buysense-online-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://buysense.online/api
  baseurl_source: declared
  description: The Products API from BuySense, for products.
  name: BuySense Products API
  slug: buysense-online-products-api
- baseURL: https://buysense.online/api
  baseurl_source: declared
  description: The Quotes API from BuySense, for quotes.
  name: BuySense Quotes API
  slug: buysense-online-quotes-api
- baseURL: https://buysense.online/api
  baseurl_source: declared
  description: The Rfqs API from BuySense, for rfqs.
  name: BuySense Rfqs API
  slug: buysense-online-rfqs-api
- baseURL: https://buysense.online/api
  baseurl_source: declared
  description: The Usage API from BuySense, for usage.
  name: BuySense Usage API
  slug: buysense-online-usage-api
- baseURL: https://buysense.online/api
  baseurl_source: declared
  description: The Watches API from BuySense, for watches.
  name: BuySense Watches API
  slug: buysense-online-watches-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/buysense-online/agentic-access/buysense-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buysense-online-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/buysense-online/plans/buysense-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buysense-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/buysense-online/rules/buysense-online-rules.yml
  title: ''
  type: Spectral
  url: rules/buysense-online-rules.yml
- group: agent
  href: https://artifacts.apis.io/buysense-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/buysense-online/authentication/buysense-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buysense-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/buysense-online/errors/buysense-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buysense-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buysense-online/conformance/buysense-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buysense-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/buysense-online/llms/buysense-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buysense-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/buysense-online/mcp/buysense-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buysense-online-mcp.yml
- group: other
  href: https://artifacts.apis.io/buysense-online/hosts/buysense-online-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/buysense-online-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buysense.online/legal/terms
- group: build
  title: ''
  type: SDKs
  url: https://buysense.online/sdk/buysense.mjs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buysense.online/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://buysense.online/pricing
- group: start
  title: ''
  type: Login
  url: https://buysense.online/account/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://buysense.online/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://buysense.online/tools/home-office-planner
- group: auth
  href: https://artifacts.apis.io/buysense-online/security/buysense-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buysense-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buysense.online
- group: docs
  title: ''
  type: Documentation
  url: https://buysense.online/developers/docs
created: '2026-12-23'
description: BuySense provides a product search platform that aggregates live offers, price checks, and supplier quotes. Users can compare total costs, request quotes, and access buy‑now‑or‑wait pricing via its API. The service supports RFQ creation, price comparison across trusted sellers, and integrates AI‑driven recommendations, aiming to help shoppers make confident purchasing decisions.
image: https://buysense.online/og-image-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at buysense.online requiring an API key.
  name: BuySense MCP Server
  slug: buysense-online-mcp-yml
modified: '2026-12-23'
name: BuySense
nav: Providers
network: true
overview: 'BuySense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Products API, Quotes API, Rfqs API, and 2 more. Tagged areas include Product Search, Price Comparison, Quotation Analysis, and AI Agents.


  The BuySense catalog on APIs.io includes 1 Spectral governance ruleset.


  BuySense''s developer surface includes authentication, pricing, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: BuySense Plans Pricing
  plan_count: 3
  slug: buysense-online-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: BuySense API Rules
  rule_count: 34
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 1
  slug: buysense-online-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 46.8
    developer_ergonomics: 55.1
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BuySense Authentication
  slug: buysense-online-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BuySense Domain Security
  slug: buysense-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-products
  slug: buysense-online-search
  url: https://artifacts.apis.io/buysense-online/skills/buysense-online-search.md
slug: buysense-online
tags:
- Product Search
- Price Comparison
- Quotation Analysis
- AI Agents
website: https://buysense.online
---
