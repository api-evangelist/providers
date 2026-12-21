---
access_model:
  confidence: high
  label: Partner-provisioned · No public self-serve API
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/butn/security/butn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/butn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.butn.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.butn.co/funding-solutions
- group: company
  title: ''
  type: Blog
  url: https://www.butn.co/news
- group: operate
  title: ''
  type: Support
  url: https://www.butn.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.butn.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.butn.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/butn
- group: start
  title: ''
  type: Login
  url: https://app.butn.co/s/
- group: commercial
  href: https://artifacts.apis.io/butn/terms/butn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/butn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/butn/privacy/butn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/butn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/butn/eligibility/butn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/butn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/butn/data-license/butn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/butn-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: Partner‑provisioned APIs require authentication and no public documentation is available.
  evidence:
  - status: 200
    url: https://www.butn.co
  reason: auth-required
  state: gated
created: '2026-07-24'
description: 'Butn is an Australian embedded-finance company that funds business cashflow at the point of transaction, plugging invoice finance, outsourced credit terms, and supplier "pay now, settle later" directly into the platforms its business customers already use. Its funding products — Butn X (invoice finance to draw cash early against receivables), Butn Terms (outsourced buyer credit where Butn carries the risk), and Butn Pay (paying suppliers upfront in exchange for extended repayment) — are designed to be embedded into partner marketplaces, accounting tools, and B2B platforms such as MYOB, Salesforce, and FoodByUs rather than sold as a standalone destination. Butn sits in the spend / accounts payable and accounts receivable financing layer of Australia''s payments market, where money movement rides the New Payments Platform and the banks opened by the Consumer Data Right. Its integration and embedding are delivered through private, partner-provisioned APIs: Butn markets "plug and
  play" embedding for partners but does not operate a public self-serve developer portal, publish downloadable OpenAPI/Swagger definitions, or expose openly documented API reference material as of this profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Butn
nav: Providers
network: true
overview: 'Butn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Australia, Embedded Finance, Invoice Finance, and Accounts Receivable.


  Butn''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/butn/butn-2026-07-25T204119.png
security:
- kind: domain-security
  name: Butn Domain Security
  slug: butn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: butn
tags:
- Payments
- Australia
- Embedded Finance
- Invoice Finance
- Accounts Receivable
- Accounts Payable
- B2B BNPL
- Business Lending
- Cash Flow
- Working Capital
website: https://www.butn.co/
---
