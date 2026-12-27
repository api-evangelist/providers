---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 42.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Exchange rates API providing conversion, rates and history.
  name: FX MCP API
  slug: fx-mcp-api
- baseURL: https://fx-mcp.com
  baseurl_source: declared
  description: Exchange rates for 200 currencies from 112 central banks, conversion and daily history back to 1948, for any AI assistant, through one MCP server or REST API.
  name: FX MCP Api API
  slug: fx-mcp-api-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/fx-mcp-com/plans/fx-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fx-mcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fx-mcp-com/rules/fx-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fx-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fx-mcp-com/json-ld/fx-mcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fx-mcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fx-mcp-com/vocabulary/fx-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fx-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fx-mcp-com/data-model/fx-mcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fx-mcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fx-mcp-com/security/fx-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fx-mcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fx-mcp-com/errors/fx-mcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fx-mcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fx-mcp-com/conformance/fx-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fx-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fx-mcp-com/llms/fx-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fx-mcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/fx-mcp-com/well-known/fx-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fx-mcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/fx-mcp-com/well-known/fx-mcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fx-mcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/fx-mcp-com/well-known/fx-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fx-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fx-mcp-com/hosts/fx-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fx-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fx-mcp-com/vendors/fx-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fx-mcp-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://fx-mcp.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://fx-mcp.com/connect
- group: auth
  href: https://artifacts.apis.io/fx-mcp-com/security/fx-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fx-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fx-mcp-com/security/fx-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fx-mcp-com-domain-security.yml
- group: company
  href: https://fx-mcp.com/
  title: ''
  type: Website
  url: https://fx-mcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://fx-mcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fx-mcp.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://fx-mcp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fx-mcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fx-mcp.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://fx-mcp.com/status
- group: company
  title: ''
  type: Blog
  url: https://fx-mcp.com/blog
created: '2026-12-16'
description: FX MCP provides an exchange rate API and an MCP server designed for AI agents. It offers conversion of money using rates from 112 central banks, with daily historical data dating back to 1948. Users can obtain a free API key, access tools, pricing information, and documentation directly from the site. The platform integrates with popular AI assistants such as Claude and ChatGPT, enabling custom connector setups for seamless financial data integration.
image: https://fx-mcp.com/icon.png
jsonld:
- class_count: 1
  name: Fx Mcp Com Context
  property_count: 6
  slug: fx-mcp-com-context
layout: provider
modified: '2026-12-16'
name: FX MCP
nav: Providers
network: true
overview: 'FX MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Company, Exchange Rate, Artificial Intelligence, and Finance.


  The FX MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FX MCP''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: FX MCP Plans Pricing
  plan_count: 5
  slug: fx-mcp-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: FX MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: fx-mcp-com-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FX MCP Domain Security
  slug: fx-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FX MCP Vulnerability Disclosure
  slug: fx-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fx-mcp-com
tags:
- Company
- Exchange Rate
- Artificial Intelligence
- Finance
website: https://fx-mcp.com/
---
