---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - apis
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The AIS Client Portal is the secure area where financial advisors and individual investors reach AIS statements, performance reporting and account documents. Probed 2026-08-30: clients.aisgroup.com is'
  name: AIS Client Portal
  provenance: unpublished
  slug: ais-client-portal
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/ais/plans/ais-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ais-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ais/rate-limits/ais-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ais-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ais/finops/ais-finops.yml
  title: ''
  type: FinOps
  url: finops/ais-finops.yml
- group: auth
  href: https://artifacts.apis.io/ais/security/ais-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ais-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ais/llms/ais-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ais-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.aisgroup.com
- group: operate
  title: ''
  type: Contact
  url: https://www.aisgroup.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aisgroup.com/privacy-policy
coverage:
  checked: '2026-08-30'
  detail: AIS Capital Management, L.P. is a registered investment manager whose product is a managed global-macro program, not software — the Drupal marketing site has no developer, docs or API path, and the one "portal" in the profile is a white-labeled Onehub workspace that redirects to ws.onehub.com/signin, so the only API in reach belongs to a vendor rather than to AIS.
  evidence:
  - status: 404
    url: https://www.aisgroup.com/developers
  - status: 404
    url: https://www.aisgroup.com/openapi.json
  - status: 404
    url: https://www.aisgroup.com/.well-known/api-catalog
  - status: 404
    url: https://clients.aisgroup.com/.well-known/agent-card.json
  - status: 200
    url: https://www.aisgroup.com/api
  - status: 200
    url: https://www.aisgroup.com/
  reason: not-a-software-company
  state: none
created: '2025-01-01'
description: 'AIS Group — trading as AIS Capital Management, L.P., where AIS stands for "Applied Intelligence Strategies" — is an investment management firm running absolute-return, global macro programs for financial advisors and individual investors. It combines discretionary macroeconomic and intermarket research (the Multi-Asset Allocation Portfolio family) with systematic, shorter-horizon models (the Frontera programs), trading only liquid instruments listed on major exchanges and describing its methodology as transparent rather than black-box. The firm is an investment manager rather than a software vendor: it publishes no public API, no developer program and no machine-readable contract, and its client portal is a licensed third-party workspace rather than software it operates.'
features:
- description: Quantitative analysis across commodity, currency, equity, and fixed-income markets to identify investment opportunities.
  name: Global Investment Analytics
- description: Investment strategies designed to provide diversifying return streams with low correlations to traditional and alternative investments.
  name: Non-Correlated Strategies
- description: Independent macroeconomic and intermarket analysis supporting tactical asset allocation and risk management decisions.
  name: Macroeconomic Research
- description: Comprehensive portfolio reporting and performance analytics accessible via the secure client portal.
  name: Client Portfolio Reporting
- description: Risk-adjusted return analysis and portfolio risk metrics to support investment decision-making.
  name: Risk Management Analytics
finops:
- has_sources: false
  method: generated
  name: AIS Group Finops
  primary_unit: request
  service_category: API
  slug: ais-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ais.png
layout: provider
modified: '2026-08-30'
name: AIS Group
nav: Providers
network: true
overview: AIS Group publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Analytics, Finance, Global Macro, Investment Analytics, and Investment Management.
plans:
- name: AIS Group Plans Pricing
  plan_count: 0
  slug: ais-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: AIS Group Rate Limits
  slug: ais-rate-limits
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ais/ais-2026-06-20T171439.png
security:
- kind: domain-security
  name: AIS Group Domain Security
  slug: ais-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ais
tags:
- Analytics
- Finance
- Global Macro
- Investment Analytics
- Investment Management
- Risk Management
use_cases:
- description: Financial advisors use AIS analytics to identify non-correlated investment strategies that reduce portfolio concentration risk.
  name: Portfolio Diversification
- description: Institutional investors leverage AIS macroeconomic research to inform tactical shifts across asset classes.
  name: Tactical Asset Allocation
- description: Investment professionals access AIS quantitative models to evaluate alternative and global investment opportunities.
  name: Alternative Investment Research
- description: Clients use the portal's reporting tools to benchmark portfolio performance against relevant indices and peer groups.
  name: Performance Benchmarking
website: https://www.aisgroup.com
---
