---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides economic series such as consumer prices, unemployment, yield curves, release dates, country statistics, exchange rates and prediction market odds.
  name: Macro MCP Economic Data API
  slug: macro-mcp-economic-data-api
- baseURL: https://macromcp.com
  baseurl_source: declared
  description: 'Economic series such as consumer prices, unemployment and the Treasury yield curve, US release dates, country statistics, exchange rates back to 1948 and prediction market odds, for any AI assistant, '
  name: Macro MCP Api API
  slug: macro-mcp-api-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/macromcp-com/plans/macromcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macromcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/macromcp-com/rules/macromcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/macromcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/macromcp-com/json-ld/macromcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/macromcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/macromcp-com/vocabulary/macromcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/macromcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/macromcp-com/data-model/macromcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/macromcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/macromcp-com/security/macromcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/macromcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macromcp-com/authentication/macromcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macromcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/macromcp-com/errors/macromcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/macromcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/macromcp-com/conformance/macromcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macromcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/macromcp-com/llms/macromcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macromcp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/macromcp-com/mcp/macromcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/macromcp-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/macromcp-com/well-known/macromcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/macromcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/macromcp-com/well-known/macromcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/macromcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/macromcp-com/well-known/macromcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macromcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/macromcp-com/hosts/macromcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macromcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/macromcp-com/vendors/macromcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macromcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macromcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://macromcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macromcp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://macromcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://macromcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://macromcp.com/connect
- group: auth
  href: https://artifacts.apis.io/macromcp-com/security/macromcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/macromcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macromcp-com/security/macromcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macromcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macromcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://macromcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://macromcp.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://macromcp.com/pricing
- group: agent
  title: ''
  type: llms.txt
  url: https://macromcp.com/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://macromcp.com/mcp
created: '2026-12-16'
description: Macro MCP provides an economic data API and MCP server designed for AI agents, offering access to inflation, employment, interest rates, yield curves, release dates, country statistics, exchange rates back to 1948, and prediction market odds. The service includes a free tier with 1,000 credits per month and supports integration with popular AI tools such as Claude, ChatGPT, and VS Code. It aims to simplify data retrieval for developers building AI-driven applications, delivering reliable, up-to-date economic indicators through a straightforward REST interface.
image: https://macromcp.com/icon.png
jsonld:
- class_count: 1
  name: Macromcp Com Context
  property_count: 6
  slug: macromcp-com-context
layout: provider
mcp_servers:
- description: ''
  name: Macro MCP MCP Server
  slug: mcp
modified: '2026-12-16'
name: Macro MCP
nav: Providers
network: true
overview: 'Macro MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Company, Economic Data, AI Tools, MCP Server, and REST API.


  The Macro MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Macro MCP''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, pricing, and 24 more developer resources.'
plans:
- name: Macro MCP Plans Pricing
  plan_count: 5
  slug: macromcp-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Macro MCP API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: macromcp-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.5
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Macro MCP Authentication
  slug: macromcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Macro MCP Domain Security
  slug: macromcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Macro MCP Vulnerability Disclosure
  slug: macromcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: macromcp-com
tags:
- Company
- Economic Data
- AI Tools
- MCP Server
- REST API
website: https://macromcp.com/
---
