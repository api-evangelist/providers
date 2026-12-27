---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SAIKYO Exchange Agentic Access
  operation_count: 10
  slug: saikyo-exchange-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://saikyo.exchange
  baseurl_source: declared
  description: The Public API from SAIKYO Exchange — 10 operation(s) for public.
  name: SAIKYO Exchange Public API
  slug: saikyo-exchange-public-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/saikyo-exchange/agentic-access/saikyo-exchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saikyo-exchange-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/saikyo-exchange/plans/saikyo-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saikyo-exchange-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saikyo-exchange/rules/saikyo-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/saikyo-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/saikyo-exchange/json-ld/saikyo-exchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saikyo-exchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/saikyo-exchange/vocabulary/saikyo-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saikyo-exchange-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saikyo-exchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saikyo-exchange/data-model/saikyo-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saikyo-exchange-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://saikyo.exchange/rules
- group: design
  href: https://artifacts.apis.io/saikyo-exchange/errors/saikyo-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saikyo-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saikyo-exchange/conformance/saikyo-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saikyo-exchange-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saikyo-exchange/llms/saikyo-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saikyo-exchange-llms.txt
- group: agent
  href: https://artifacts.apis.io/saikyo-exchange/mcp/saikyo-exchange-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saikyo-exchange-mcp.yml
- group: auth
  href: https://artifacts.apis.io/saikyo-exchange/well-known/saikyo-exchange-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saikyo-exchange-security.txt
- group: agent
  href: https://artifacts.apis.io/saikyo-exchange/well-known/saikyo-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saikyo-exchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/saikyo-exchange/hosts/saikyo-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saikyo-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/saikyo-exchange/vendors/saikyo-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saikyo-exchange-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://saikyo.exchange/support
- group: start
  title: ''
  type: SignUp
  url: https://saikyo.exchange/register
- group: docs
  title: ''
  type: Documentation
  url: https://saikyo.exchange/guides
- group: docs
  title: ''
  type: APIReference
  url: https://saikyo.exchange/llms.txt
- group: auth
  href: https://artifacts.apis.io/saikyo-exchange/security/saikyo-exchange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saikyo-exchange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saikyo-exchange/security/saikyo-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saikyo-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saikyo.exchange/
created: '2026-11-23'
description: SAIKYO Exchange (Сайко) is a cryptocurrency exchange platform based in Russia, offering swapping of USDT, BTC and other digital assets for rubles. It provides services such as AML/KYC verification, 24/7 support, an Omega Wallet card, and a Saikyo Shop for purchases. The platform emphasizes security, warning users against scams and promoting transactions only through its website, Telegram bot, or MiniApp.
image: https://saikyo.exchange/img/saikyo-logo.svg
json_schemas:
- name: AmlCheckRequest
  property_count: 3
  slug: saikyo-exchange-aml-check-request
- name: AmlCheckResponse
  property_count: 11
  slug: saikyo-exchange-aml-check-response
jsonld:
- class_count: 2
  name: Saikyo Exchange Context
  property_count: 14
  slug: saikyo-exchange-context
layout: provider
mcp_servers:
- description: Remote MCP server at saikyo.exchange.
  name: SAIKYO Exchange MCP Server
  slug: saikyo-exchange-mcp-yml
modified: '2026-11-23'
name: SAIKYO Exchange
nav: Providers
network: true
overview: 'SAIKYO Exchange publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Cryptocurrency, Exchange, Russia, AML, and KYC.


  The SAIKYO Exchange catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SAIKYO Exchange''s developer surface includes support, signup flow, documentation, API reference, and 19 more developer resources.'
plans:
- name: SAIKYO Exchange Plans Pricing
  plan_count: 1
  slug: saikyo-exchange-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SAIKYO Exchange API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: saikyo-exchange-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 20.6
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 27.2
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SAIKYO Exchange Domain Security
  slug: saikyo-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SAIKYO Exchange Vulnerability Disclosure
  slug: saikyo-exchange-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: saikyo-exchange
tags:
- Cryptocurrency
- Exchange
- Russia
- AML
- KYC
website: https://saikyo.exchange/
---
