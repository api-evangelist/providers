---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides free MCP (Model Context Protocol) access to US equity data for AI models, including prices, fundamentals, SEC filings, and technical indicators. No API key or authentication required.
  name: Shibui Finance MCP API
  slug: shibui-finance-mcp-api
- baseURL: https://mcp.shibui.finance
  baseurl_source: declared
  description: 'Shibui Finance API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Shibui Finance API
  slug: shibui-finance-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/shibui-finance/rules/shibui-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/shibui-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/shibui-finance/vocabulary/shibui-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shibui-finance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shibui-finance/conformance/shibui-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shibui-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shibui-finance/llms/shibui-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shibui-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/shibui-finance/well-known/shibui-finance-api-crichter-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shibui-finance-api-crichter-io-security.txt
- group: agent
  href: https://artifacts.apis.io/shibui-finance/well-known/shibui-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shibui-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/shibui-finance/hosts/shibui-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shibui-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/shibui-finance/vendors/shibui-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shibui-finance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shibui-finance/security/shibui-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shibui-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shibui.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://shibui.finance/guide-best-mcp-server-stock-data
- group: start
  title: ''
  type: GettingStarted
  url: https://shibui.finance/guide-stock-data-into-claude
- group: company
  title: ''
  type: Blog
  url: https://www.crichter.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/christianrichter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shibui.finance/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shibui.finance/privacy
coverage:
  checked: '2026-11-24'
  detail: Provider docs are HTML pages rendered via JavaScript with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://shibui.finance/guide-financial-data-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Shibui Finance provides a free, no‑API‑key connector for Claude that delivers daily‑updated stock market data, including prices, fundamentals, technical indicators, and SEC filings for over 10,000 US equities. Built by data engineer Christian Richter in Berlin, the bootstrapped project offers open access to financial datasets, workflow guides, and integration examples, aiming to prevent AI hallucinations in financial analysis.
image: https://shibui.finance/assets/og-image.png
layout: provider
modified: '2026-11-24'
name: Shibui Finance
nav: Providers
network: true
overview: 'Shibui Finance is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including MCP API, and 1 more. Tagged areas include Company, Finance, Data, Stocks, and Artificial Intelligence.


  The Shibui Finance catalog on APIs.io includes 1 Spectral governance ruleset.


  Shibui Finance''s developer surface includes documentation, getting-started guide, engineering blog, and 13 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Shibui Finance API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: shibui-finance-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.66
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shibui Finance Domain Security
  slug: shibui-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shibui-finance
tags:
- Company
- Finance
- Data
- Stocks
- Artificial Intelligence
website: https://shibui.finance/
---
