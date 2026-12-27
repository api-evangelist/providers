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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.texttoquant.com/api
  baseurl_source: declared
  description: REST API for TextToQuant platform
  name: TextToQuant API
  slug: texttoquant-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/texttoquant-com/plans/texttoquant-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/texttoquant-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/texttoquant-com/json-ld/texttoquant-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/texttoquant-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/texttoquant-com/vocabulary/texttoquant-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/texttoquant-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/texttoquant-com/data-model/texttoquant-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/texttoquant-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/texttoquant-com/conventions/texttoquant-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/texttoquant-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/texttoquant-com/conventions/texttoquant-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/texttoquant-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.texttoquant.com/security
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/authentication/texttoquant-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/texttoquant-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/texttoquant-com/lifecycle/texttoquant-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/texttoquant-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/texttoquant-com/lifecycle/texttoquant-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/texttoquant-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/texttoquant-com/conformance/texttoquant-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/texttoquant-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/texttoquant-com/llms/texttoquant-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/texttoquant-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/texttoquant-com/mcp/texttoquant-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/texttoquant-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/well-known/texttoquant-com-texttoquant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/texttoquant-com-texttoquant-security.txt
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/well-known/texttoquant-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/texttoquant-com-security.txt
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/well-known/texttoquant-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/texttoquant-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/texttoquant-com/well-known/texttoquant-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/texttoquant-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/texttoquant-com/hosts/texttoquant-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/texttoquant-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/texttoquant-com/vendors/texttoquant-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/texttoquant-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.texttoquant.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.texttoquant.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.texttoquant.com\
- group: docs
  title: ''
  type: APIReference
  url: https://www.texttoquant.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TextToQuant
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/security/texttoquant-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/texttoquant-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/security/texttoquant-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/texttoquant-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/texttoquant-com/security/texttoquant-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texttoquant-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://texttoquant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.texttoquant.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.texttoquant.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.texttoquant.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.texttoquant.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.texttoquant.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.texttoquant.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.texttoquant.com/academy
created: '2026-11-25'
description: TextToQuant provides an AI‑driven platform that lets users turn trading ideas into executable strategies, backtest them against a decade of market data, and receive detailed performance reports. The service offers a hosted MCP server, tools, and a comprehensive API surface for building custom indicators, portfolios, and automated trading workflows. It includes documentation, pricing plans, and a community gallery of shared strategies.
image: https://www.texttoquant.com/opengraph-image?a19a4c2ba312da3f
jsonld:
- class_count: 1
  name: Texttoquant Com Context
  property_count: 5
  slug: texttoquant-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.texttoquant.com requiring OAuth.
  name: TextToQuant MCP Server
  slug: texttoquant-com-mcp-yml
modified: '2026-11-25'
name: TextToQuant
nav: Providers
network: true
overview: 'TextToQuant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trading, and Backtesting.


  The TextToQuant catalog on APIs.io includes 1 JSON-LD context.


  TextToQuant''s developer surface includes authentication, changelog, API reference, documentation, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: TextToQuant Plans Pricing
  plan_count: 4
  slug: texttoquant-com-plans-pricing
random_paper: 37
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 20.6
      score: 36.4
      weight: 0.15
    base: 48.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.3
    catalog_earned_first_party: 12.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 8.3
    contract_quality: 45.0
    developer_ergonomics: 51.2
    discoverability: 76.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: TextToQuant Authentication
  slug: texttoquant-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TextToQuant Domain Security
  slug: texttoquant-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TextToQuant Vulnerability Disclosure
  slug: texttoquant-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TextToQuant Trust Center
  slug: texttoquant-com-trust-center
  summary_line: trust center published
slug: texttoquant-com
tags:
- Company
- Artificial Intelligence
- Trading
- Backtesting
website: https://texttoquant.com/
---
