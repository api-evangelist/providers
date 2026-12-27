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
- description: BNP Paribas Corporate and Institutional Banking (CIB) API platform provides programmatic access to capital markets, payment services, securities services, advisory, finance, and treasury solutions for
  name: BNP Paribas CIB API
  slug: bnp-paribas-cib-api
- description: 'BNP Paribas Open Banking APIs provide PSD2-compliant payment services and account information access including check availability of funds for card-based payment instrument issuers, SEPA direct debit '
  name: BNP Paribas Open Banking API
  slug: bnp-paribas-open-banking-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/bnp-paribas/plans/bnp-paribas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bnp-paribas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bnp-paribas/rate-limits/bnp-paribas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bnp-paribas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bnp-paribas/finops/bnp-paribas-finops.yml
  title: ''
  type: FinOps
  url: finops/bnp-paribas-finops.yml
- group: auth
  href: https://artifacts.apis.io/bnp-paribas/security/bnp-paribas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bnp-paribas-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bnpparibas
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bnp-paribas
- group: company
  title: ''
  type: Website
  url: https://www.bnpparibas.com
- group: start
  title: ''
  type: Portal
  url: https://developers.cib.bnpparibas.com/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cib.bnpparibas.com/how-to
- group: start
  title: ''
  type: OpenBankingPortal
  url: https://apistore.bnpparibas
- group: operate
  title: ''
  type: FAQ
  url: https://developers.cib.bnpparibas.com/faq
- group: company
  title: ''
  type: Blog
  url: https://developers.cib.bnpparibas.com/rss.xml
created: '2025-02-08'
description: BNP Paribas is a leading international banking group providing a wide range of financial services to individuals, businesses, and institutions worldwide. The company offers APIs through its CIB Developer Portal covering capital markets, payment services, securities services, and open banking integrations for corporate and institutional clients.
finops:
- has_sources: false
  method: generated
  name: BNP Paribas Finops
  primary_unit: request
  service_category: API
  slug: bnp-paribas-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bnp-paribas.png
layout: provider
modified: '2026-04-21'
name: BNP Paribas
nav: Providers
network: true
overview: 'BNP Paribas is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Finance, Payments, Capital Markets, and Open Banking.


  BNP Paribas'' developer surface includes developer portal, getting-started guide, FAQ, engineering blog, and 8 more developer resources.'
plans:
- name: BNP Paribas Plans Pricing
  plan_count: 3
  slug: bnp-paribas-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: BNP Paribas Rate Limits
  slug: bnp-paribas-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 12.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bnp-paribas/bnp-paribas-2026-06-20T173543.png
security:
- kind: domain-security
  name: BNP Paribas Domain Security
  slug: bnp-paribas-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bnp-paribas
tags:
- Banking
- Finance
- Payments
- Capital Markets
- Open Banking
website: https://www.bnpparibas.com
---
