---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Wintrust's commercial "API banking" for treasury clients. Rather than a documented REST API, Wintrust connects business customers directly to its secure file transfer protocol (SFTP) for account balan
  name: Wintrust Treasury Management API Banking (SFTP)
  slug: wintrust-treasury-api-banking
- description: Wintrust does not expose a direct consumer open-banking API. Third-party applications reach Wintrust / iBusinessBanking account balances, transaction history and account-holder data through open-banki
  name: Wintrust Open Banking Data Access (Plaid, aggregator-mediated)
  slug: wintrust-open-banking-aggregator-access
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/wintrust-financial/plans/wintrust-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wintrust-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wintrust-financial/rate-limits/wintrust-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wintrust-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wintrust-financial/finops/wintrust-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/wintrust-financial-finops.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wintrust.com/privacy-information.html
- group: auth
  href: https://artifacts.apis.io/wintrust-financial/security/wintrust-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wintrust-financial-domain-security.yml
- group: design
  href: https://artifacts.apis.io/wintrust-financial/conformance/wintrust-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wintrust-financial-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wintrust-financial/llms/wintrust-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wintrust-financial-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.wintrust.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.wintrust.com/business-solutions/mid-market/banking/treasury-management.html
- group: company
  title: ''
  type: Blog
  url: https://www.wintrust.com/financial-education.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wintrust-financial-corporation
- group: other
  href: https://artifacts.apis.io/wintrust-financial/privacy/wintrust-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wintrust-financial-privacy-policy.yml
created: '2026-04-19'
description: Wintrust Financial Corporation is a Rosemont, Illinois-based financial holding company operating a network of chartered community banks (Wintrust Bank, N.A. and its affiliates) primarily across Illinois, Wisconsin, Indiana and Florida, plus specialty lending, wealth management and mortgage businesses. Wintrust does not publish a first-party public developer portal or downloadable API specifications; its programmatic surface is delivered through commercial treasury management. Wintrust describes "API banking" that connects businesses directly to its secure file transfer protocol (SFTP) for account balance and activity reporting, payment files (Positive Pay, ACH, wires, EDI, lockbox) and data-format translation (NACHA, EDI 820, BAI2). Consumer and small-business account data is reachable to third parties through open-banking aggregators — Plaid is the confirmed aggregator supporting Wintrust / iBusinessBanking access.
finops:
- has_sources: true
  method: generated
  name: Wintrust Financial Finops
  primary_unit: ''
  service_category: Banking
  slug: wintrust-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wintrust-financial.png
layout: provider
modified: '2026-07-25'
name: Wintrust Financial
nav: Providers
network: true
overview: 'Wintrust Financial is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Treasury Management, Commercial Banking, and Open Banking.


  Wintrust Financial''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Wintrust Financial Plans Pricing
  plan_count: 1
  slug: wintrust-financial-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Wintrust Financial Rate Limits
  slug: wintrust-financial-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 20.4
      score: 7.1
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wintrust-financial/wintrust-financial-2026-06-20T201518.png
security:
- kind: domain-security
  name: Wintrust Financial Domain Security
  slug: wintrust-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wintrust-financial
tags:
- Banking
- Financial Services
- Treasury Management
- Commercial Banking
- Open Banking
- United States
website: https://www.wintrust.com
---
