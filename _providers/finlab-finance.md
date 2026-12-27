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
- description: Data API for FinLab providing market data and AI-driven insights
  name: FinLab API
  slug: finlab-api
- baseURL: https://finlab.finance
  baseurl_source: declared
  description: 'FinLab API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FinLab API
  slug: finlab-finance-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/finlab-finance/plans/finlab-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finlab-finance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finlab-finance/rules/finlab-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/finlab-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/finlab-finance/vocabulary/finlab-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finlab-finance-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/finlab-finance/changelog/finlab-finance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finlab-finance-changelog.yml
- group: design
  href: https://artifacts.apis.io/finlab-finance/conformance/finlab-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finlab-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finlab-finance/llms/finlab-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finlab-finance-llms.txt
- group: other
  href: https://artifacts.apis.io/finlab-finance/hosts/finlab-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finlab-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/finlab-finance/vendors/finlab-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finlab-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finlab.finance/terms
- group: operate
  title: ''
  type: Support
  url: https://studio.finlab.finance/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finlab.finance/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koreal6803
- group: docs
  title: ''
  type: APIReference
  url: https://studio.finlab.finance/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://studio.finlab.finance/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/finlab-finance/security/finlab-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finlab-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finlab.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://studio.finlab.finance/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://finlab.finance/payment?intent=vip
- group: company
  title: ''
  type: Blog
  url: https://finlab.finance/blog
coverage:
  checked: '2026-11-08'
  detail: Main site returns a JavaScript shell; rendered docs contain no machine‑readable OpenAPI spec
  evidence:
  - status: 200
    url: https://finlab.finance/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FinLab provides an AI‑powered quantitative investment research platform offering data APIs, backtesting tools, and strategy libraries for Taiwan and US stock markets. Users can access historical price, financial statements, and AI‑driven stock selection via a comprehensive data API, with documentation in Chinese and English.
image: https://finlab.finance/og-image.png
layout: provider
modified: '2026-11-08'
name: FinLab
nav: Providers
network: true
overview: 'FinLab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Quantitative, Data API, and Stock Market.


  The FinLab catalog on APIs.io includes 1 Spectral governance ruleset.


  FinLab''s developer surface includes changelog, support, API reference, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: FinLab Plans Pricing
  plan_count: 5
  slug: finlab-finance-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: FinLab API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: finlab-finance-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 31.5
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FinLab Domain Security
  slug: finlab-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finlab-finance
tags:
- Finance
- Artificial Intelligence
- Quantitative
- Data API
- Stock Market
website: https://finlab.finance/
---
