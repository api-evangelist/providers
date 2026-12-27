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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bloomberg Tax Research web application (subscription, login required). No public developer API, API documentation or machine-readable contract is published; the previously recorded api.bloombergtax.co
  name: Bloomberg Tax Research API
  slug: btax-research-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/bloomberg-tax-research/well-known/bloomberg-tax-research-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-tax-research-www-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-tax-research/well-known/bloomberg-tax-research-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-tax-research-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tax-research/hosts/bloomberg-tax-research-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-tax-research-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tax-research/vendors/bloomberg-tax-research-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-tax-research-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-research/plans/bloomberg-tax-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-tax-research-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-tax-research/rate-limits/bloomberg-tax-research-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-tax-research-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-research/finops/bloomberg-tax-research-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-tax-research-finops.yml
- group: company
  title: ''
  type: Website
  url: https://pro.bloombergtax.com/products/research/
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-tax-research/security/bloomberg-tax-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-tax-research-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://pro.bloombergtax.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-research/terms/bloomberg-tax-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-tax-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tax-research/eligibility/bloomberg-tax-research-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-tax-research-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-tax-research/ai-preferences/bloomberg-tax-research-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-tax-research-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-research/data-license/bloomberg-tax-research-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-tax-research-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pro.bloombergtax.com/products/research/
- group: start
  title: ''
  type: Login
  url: https://go.bloombergtax.com/tax_login?target=https%3A%2F%2Fwww.bloomberglaw.com%2Fproduct%2Ftax
- group: operate
  title: ''
  type: Support
  url: https://www.bloombergindustry.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://pro.bloombergtax.com/insights/
coverage:
  checked: '2026-11-25'
  detail: Bloomberg Tax Research is sold as a login-gated web application (go.bloombergtax.com login to bloomberglaw.com/product/tax); its product page names no API, and the previously recorded api.bloombergtax.com base does not resolve in DNS.
  evidence:
  - status: 200
    url: https://pro.bloombergtax.com/products/research/
  - status: 0
    url: https://api.bloombergtax.com/
  - status: 404
    url: https://pro.bloombergtax.com/tax-research/
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Bloomberg Tax Research provides tax professionals with comprehensive access to primary sources, expert practitioner analysis, portfolios, and tax news for conducting in-depth tax research. The platform covers federal income tax, state and local tax (SALT), international tax, estate planning, benefits, payroll, and transfer pricing research.
features:
- description: Practitioner-authored portfolio analysis on tax topics.
  name: Tax Portfolios
- description: Access to Internal Revenue Code, Treasury regulations, and rulings.
  name: Primary Sources
- description: State and local tax research across all 50 states.
  name: State Tax Research
- description: Global tax research covering international income tax and treaties.
  name: International Tax Research
- description: Breaking tax news and regulatory updates.
  name: Tax News
- description: Payroll tax and employee benefits research and compliance.
  name: Payroll and Benefits
finops:
- has_sources: false
  method: generated
  name: Bloomberg Tax Research Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-tax-research-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-tax-research.png
layout: provider
modified: '2026-11-25'
name: Bloomberg Tax Research
nav: Providers
network: true
overview: 'Bloomberg Tax Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tax Research, Federal Tax, State Tax, International Tax, and Tax Analysis.


  Bloomberg Tax Research''s developer surface includes developer portal, documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: Bloomberg Tax Research Plans Pricing
  plan_count: 3
  slug: bloomberg-tax-research-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Bloomberg Tax Research Rate Limits
  slug: bloomberg-tax-research-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 13.3
      score: 21.9
      weight: 0.15
    base: 23.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 16.7
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-tax-research/bloomberg-tax-research-2026-06-20T173508.png
security:
- kind: domain-security
  name: Bloomberg Tax Research Domain Security
  slug: bloomberg-tax-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloomberg-tax-research
tags:
- Tax Research
- Federal Tax
- State Tax
- International Tax
- Tax Analysis
- Bloomberg Tax
use_cases:
- description: Research complex federal income tax issues with authoritative sources.
  name: Federal Tax Research
- description: Research state tax obligations and filing requirements.
  name: State Tax Compliance
- description: Analyze international tax structures and treaty positions.
  name: International Tax Planning
- description: Research estate, gift, and generation-skipping transfer tax issues.
  name: Estate Planning
website: https://pro.bloombergtax.com/products/research/
---
