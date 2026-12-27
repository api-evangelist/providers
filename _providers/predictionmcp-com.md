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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Prediction MCP Agentic Access
  operation_count: 12
  slug: predictionmcp-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://predictionmcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Prediction MCP Feedback API
  slug: predictionmcp-com-feedback-api
- baseURL: https://predictionmcp.com
  baseurl_source: declared
  description: 'Google News: Top headlines per country and topic, and news search across publishers.'
  name: Prediction MCP Google News API
  slug: predictionmcp-com-google-news-api
- baseURL: https://predictionmcp.com
  baseurl_source: declared
  description: 'Prediction markets: Questions people trade on, with the current odds and how those odds have moved.'
  name: Prediction MCP Prediction API
  slug: predictionmcp-com-prediction-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/predictionmcp-com/agentic-access/predictionmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/predictionmcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/predictionmcp-com/plans/predictionmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/predictionmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/predictionmcp-com/rules/predictionmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/predictionmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/predictionmcp-com/json-ld/predictionmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/predictionmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/predictionmcp-com/vocabulary/predictionmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/predictionmcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/predictionmcp-com/data-model/predictionmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/predictionmcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/predictionmcp-com/security/predictionmcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/predictionmcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/predictionmcp-com/errors/predictionmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/predictionmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/predictionmcp-com/conformance/predictionmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/predictionmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/predictionmcp-com/llms/predictionmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/predictionmcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/predictionmcp-com/well-known/predictionmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/predictionmcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/predictionmcp-com/well-known/predictionmcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/predictionmcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/predictionmcp-com/well-known/predictionmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/predictionmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/predictionmcp-com/hosts/predictionmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/predictionmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/predictionmcp-com/vendors/predictionmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/predictionmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://predictionmcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://predictionmcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://predictionmcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://predictionmcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://predictionmcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://predictionmcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://predictionmcp.com/connect
- group: auth
  href: https://artifacts.apis.io/predictionmcp-com/authentication/predictionmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/predictionmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/predictionmcp-com/security/predictionmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/predictionmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/predictionmcp-com/security/predictionmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predictionmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://predictionmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://predictionmcp.com/docs
created: '2026-12-16'
description: Prediction MCP provides a prediction market platform and MCP (Machine Control Protocol) server for AI agents to create, trade, and settle prediction contracts. The service offers APIs for market data, order placement, outcome resolution, and integration with AI models. It aims to enable decentralized forecasting and automated decision-making across various domains, supporting both public and private prediction markets with secure, real-time interactions.
image: https://predictionmcp.com/icon.png
jsonld:
- class_count: 1
  name: Predictionmcp Com Context
  property_count: 6
  slug: predictionmcp-com-context
layout: provider
modified: '2026-12-16'
name: Prediction MCP
nav: Providers
network: true
overview: 'Prediction MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Feedback API, Google News API, and Prediction API. Tagged areas include Company, Prediction-Market, AI Agents, MCP Server, and Forecasting.


  The Prediction MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prediction MCP''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, and 22 more developer resources.'
plans:
- name: Prediction MCP Plans Pricing
  plan_count: 5
  slug: predictionmcp-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Prediction MCP API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: predictionmcp-com-rules
score:
  band: developing
  composite: 50.3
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
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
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
  name: Prediction MCP Authentication
  slug: predictionmcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prediction MCP Domain Security
  slug: predictionmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Prediction MCP Vulnerability Disclosure
  slug: predictionmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: predictionmcp-com
tags:
- Company
- Prediction-Market
- AI Agents
- MCP Server
- Forecasting
website: https://predictionmcp.com/
---
