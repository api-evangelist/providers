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
- description: SEC filings API providing access to company filings, fund holdings, insider trades and related data.
  name: Filings MCP API
  slug: filings-mcp-api
- baseURL: https://filingsmcp.com
  baseurl_source: declared
  description: Company filings since 1994, full-text search across filings since 2001, quarterly fund holdings, insider and congress trades and reported financial statements for US public companies, for any AI assis
  name: Filings MCP Api API
  slug: filings-mcp-api-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/filingsmcp-com/plans/filingsmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filingsmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filingsmcp-com/rules/filingsmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/filingsmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/filingsmcp-com/json-ld/filingsmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filingsmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/filingsmcp-com/vocabulary/filingsmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filingsmcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/filingsmcp-com/data-model/filingsmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filingsmcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/filingsmcp-com/security/filingsmcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/filingsmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filingsmcp-com/authentication/filingsmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filingsmcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/filingsmcp-com/errors/filingsmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filingsmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filingsmcp-com/conformance/filingsmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filingsmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filingsmcp-com/llms/filingsmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filingsmcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/filingsmcp-com/well-known/filingsmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/filingsmcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/filingsmcp-com/well-known/filingsmcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/filingsmcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/filingsmcp-com/well-known/filingsmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filingsmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/filingsmcp-com/hosts/filingsmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filingsmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/filingsmcp-com/vendors/filingsmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filingsmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filingsmcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://filingsmcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filingsmcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://filingsmcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://filingsmcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://filingsmcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://filingsmcp.com/connect
- group: auth
  href: https://artifacts.apis.io/filingsmcp-com/security/filingsmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filingsmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filingsmcp-com/security/filingsmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filingsmcp-com-domain-security.yml
- group: company
  href: https://filingsmcp.com/
  title: ''
  type: Website
  url: https://filingsmcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://filingsmcp.com/docs
created: '2026-12-16'
description: Filings MCP provides an SEC filings API and MCP server for AI agents, offering access to company filings dating back to 1994, full-text search since 2001, quarterly fund holdings since 2013, and insider and congressional trades. The service enables AI assistants to retrieve annual, quarterly, and current reports, prospectuses, and fund holdings for US public companies, with a free tier of 1,000 credits per month.
image: https://filingsmcp.com/icon.png
jsonld:
- class_count: 1
  name: Filingsmcp Com Context
  property_count: 6
  slug: filingsmcp-com-context
layout: provider
modified: '2026-12-16'
name: Filings MCP
nav: Providers
network: true
overview: 'Filings MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Company, SEC, Filings, and Artificial Intelligence.


  The Filings MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Filings MCP''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Filings MCP Plans Pricing
  plan_count: 5
  slug: filingsmcp-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Filings MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: filingsmcp-com-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 20.6
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.98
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
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Filings MCP Authentication
  slug: filingsmcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Filings MCP Domain Security
  slug: filingsmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Filings MCP Vulnerability Disclosure
  slug: filingsmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: filingsmcp-com
tags:
- Company
- SEC
- Filings
- Artificial Intelligence
website: https://filingsmcp.com/
---
