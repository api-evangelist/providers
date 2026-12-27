---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/quantilia/security/quantilia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantilia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quantilia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quantilia.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.quantilia.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.quantilia.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.quantilia.com/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.quantilia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quantilia.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quantilia.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantilia/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quantilia.com/
- group: design
  href: https://artifacts.apis.io/quantilia/lifecycle/quantilia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quantilia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quantilia/conformance/quantilia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantilia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/quantilia/conformance/quantilia-conformance.yml
  title: ''
  type: Compliance
  url: conformance/quantilia-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/quantilia/plans/quantilia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantilia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quantilia/rate-limits/quantilia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantilia-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/quantilia/packages/quantilia-packages.yml
  title: ''
  type: Packages
  url: packages/quantilia-packages.yml
- group: agent
  href: https://artifacts.apis.io/quantilia/llms/quantilia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantilia-llms.txt
- group: commercial
  href: https://artifacts.apis.io/quantilia/terms/quantilia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quantilia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quantilia/privacy/quantilia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quantilia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quantilia/eligibility/quantilia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quantilia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/quantilia/data-license/quantilia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quantilia-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Quantilia markets API delivery ("Output as files, dashboards, or API feeds for downstream systems") and runs a live API host at api.quantilia.com, but that host answers HTTP 403 Forbidden from nginx to every unauthenticated request including "/", and the 48-page public sitemap contains no developer portal, API reference or specification of any kind — the contract is only reachable with a signed client agreement.
  evidence:
  - status: 403
    url: https://api.quantilia.com/
  - status: 404
    url: https://www.quantilia.com/openapi.json
  - status: 403
    url: https://www.quantilia.com/.well-known/security.txt
  - status: 200
    url: https://www.quantilia.com/sitemap_index.xml
  reason: customer-only-docs
  state: gated
created: '2026-08-17'
description: Quantilia is a Nice, France based financial data and portfolio reporting platform for institutional investors, family offices, asset managers, private banks, insurance companies and corporates and endowments. It aggregates fragmented investment data from custodian banks, fund administrators, fund managers, private equity and real estate GPs, ESG score providers and benchmark vendors such as MSCI and Bloomberg, then extracts, tests, categorizes, standardizes, labels, enriches and controls it into a single auditable reporting layer with full financial data lineage. Products cover tailored portfolio monitoring, multi-source data aggregation, security-level and private equity lookthrough, structured products monitoring, ESG and risk reports, quantitative analysis, document generation and AI services, with regulatory output for Solvency II, QRT, COREP, CRR3, SFDR, PAI and LEC29. Delivery is via dashboards, report packs, Excel, PDF and API feeds. The company states ISO-27001 certification,
  GDPR and DORA compliance, and EU/Swiss based hosting. No public developer portal, API reference or machine-readable specification is published; the API surface is delivered to contracted clients.
image: https://www.quantilia.com/wp-content/uploads/2026/05/og_quantilia_en.png
layout: provider
modified: '2026-08-17'
name: Quantilia
nav: Providers
network: true
overview: 'Quantilia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Data, Financial Data, Portfolio Reporting, and Investment Management.


  Quantilia''s developer surface includes engineering blog, support, signup flow, and 19 more developer resources.'
plans:
- name: Quantilia Plans Pricing
  plan_count: 0
  slug: quantilia-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Quantilia Rate Limits
  slug: quantilia-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 17.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quantilia/quantilia-2026-09-02T152615.png
security:
- kind: domain-security
  name: Quantilia Domain Security
  slug: quantilia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantilia
tags:
- Company
- Ai Data
- Financial Data
- Portfolio Reporting
- Investment Management
- Asset Management
- Risk Analytics
- ESG
- Private Markets
- Regulatory Reporting
- Data Aggregation
- France
website: https://www.quantilia.com/
---
