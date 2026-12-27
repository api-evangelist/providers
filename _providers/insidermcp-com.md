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
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides insider trading data, congressional trades, fund holdings, and stock information via REST endpoints.
  name: Insider MCP API
  slug: insider-mcp-api
- baseURL: https://insidermcp.com
  baseurl_source: declared
  description: 'Open-market buys and sells by company officers and directors, insider buying clusters, trades disclosed by members of Congress, quarterly fund holdings and stock prices, for any AI assistant, through '
  name: Insider MCP Api API
  slug: insider-mcp-api-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/insidermcp-com/plans/insidermcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insidermcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/insidermcp-com/rules/insidermcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/insidermcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/insidermcp-com/json-ld/insidermcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insidermcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/insidermcp-com/vocabulary/insidermcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insidermcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insidermcp-com/data-model/insidermcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insidermcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/insidermcp-com/security/insidermcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/insidermcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insidermcp-com/authentication/insidermcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insidermcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/insidermcp-com/errors/insidermcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insidermcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insidermcp-com/conformance/insidermcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insidermcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insidermcp-com/llms/insidermcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insidermcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/insidermcp-com/well-known/insidermcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insidermcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/insidermcp-com/well-known/insidermcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insidermcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/insidermcp-com/well-known/insidermcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insidermcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/insidermcp-com/hosts/insidermcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insidermcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/insidermcp-com/vendors/insidermcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insidermcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insidermcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://insidermcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insidermcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://insidermcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://insidermcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://insidermcp.com/blog
- group: auth
  href: https://artifacts.apis.io/insidermcp-com/security/insidermcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insidermcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insidermcp-com/security/insidermcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insidermcp-com-domain-security.yml
- group: company
  href: https://insidermcp.com/
  title: ''
  type: Website
  url: https://insidermcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://insidermcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://insidermcp.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://insidermcp.com/llms.txt
created: '2026-12-16'
description: Insider MCP provides an insider trading API and MCP server for AI agents, delivering data on officer and director trades, insider buying clusters, congressional trades, and quarterly fund holdings. The service offers a REST API and MCP endpoint, with free credits for testing and scalable pricing for production use, supporting integration with AI assistants like Claude and ChatGPT.
image: https://insidermcp.com/icon.png
jsonld:
- class_count: 1
  name: Insidermcp Com Context
  property_count: 6
  slug: insidermcp-com-context
layout: provider
modified: '2026-12-16'
name: Insider MCP
nav: Providers
network: true
overview: 'Insider MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Company, Insider Trading, MCP, and AI Agents.


  The Insider MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Insider MCP''s developer surface includes authentication, pricing, engineering blog, documentation, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: Insider MCP Plans Pricing
  plan_count: 5
  slug: insidermcp-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Insider MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: insidermcp-com-rules
score:
  band: developing
  composite: 45.0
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
    base: 43.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.04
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
    contract_quality: 36.5
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    conformance: derived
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
  name: Insider MCP Authentication
  slug: insidermcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Insider MCP Domain Security
  slug: insidermcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Insider MCP Vulnerability Disclosure
  slug: insidermcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: insidermcp-com
tags:
- Company
- Insider Trading
- MCP
- AI Agents
website: https://insidermcp.com/
---
