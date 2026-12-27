---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 5
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bluevine.com/help-center/getting-started
- group: company
  title: ''
  type: Website
  url: https://www.bluevine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bluevine.com/guides/
- group: operate
  title: ''
  type: Support
  url: https://support.bluevine.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bluevine.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bluevine.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bluevine.com/business-checking/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluevine.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.bluevine.com/contracts/registrationterms
- group: start
  title: ''
  type: Signup
  url: https://app.bluevine.com/signup/checking
- group: start
  title: ''
  type: Login
  url: https://app.bluevine.com/login
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/bluevine/refs/heads/main/llms/bluevine-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluevine
- group: other
  title: ''
  type: X
  url: https://x.com/bluevine
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bluevine-dev
- group: auth
  href: https://artifacts.apis.io/bluevine/security/bluevine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluevine-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/bluevine/refs/heads/main/plans/bluevine-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/bluevine/refs/heads/main/rate-limits/bluevine-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/bluevine/refs/heads/main/finops/bluevine-finops.yml
- group: other
  title: ''
  type: ProductPage
  url: https://www.bluevine.com/line-of-credit/
- group: other
  title: ''
  type: ProductPage
  url: https://www.bluevine.com/help-center/sending-payments/connecting-financial-apps
- group: commercial
  href: https://artifacts.apis.io/bluevine/terms/bluevine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluevine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluevine/privacy/bluevine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluevine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluevine/eligibility/bluevine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluevine-eligibility.yml
created: '2026-06-13'
description: Bluevine is a small business banking and lending platform offering business checking accounts, lines of credit, bill pay, invoicing, and cash flow management tools for United States small and medium businesses. Bluevine does not publish a first-party public developer API or developer portal; external programmatic connectivity is delivered through the Plaid open-banking aggregator (with Finicity/Mastercard coverage also reported) and through native app integrations to QuickBooks Online, Xero, Wave, Expensify, Stripe, Square, Gusto, Cash App, and Venmo. Deposits are FDIC-insured up to $3 million through a sweep network, with revolving credit up to $250,000 issued by Celtic Bank.
finops:
- has_sources: false
  method: generated
  name: Bluevine Finops
  primary_unit: ''
  service_category: ''
  slug: bluevine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluevine.png
jsonld:
- class_count: 0
  name: Bluevine Context
  property_count: 0
  slug: bluevine
layout: provider
modified: '2026-07-25'
name: Bluevine
nav: Providers
network: true
overview: 'Bluevine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Business Banking, Small Business, Fintech, Line of Credit, and Bill Pay.


  The Bluevine catalog on APIs.io includes 1 JSON-LD context.


  Bluevine''s developer surface includes getting-started guide, documentation, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Bluevine Plans Pricing
  plan_count: 3
  slug: bluevine-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Bluevine Rate Limits
  slug: bluevine-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 20.4
      score: 11.3
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluevine/bluevine-2026-06-20T173536.png
security:
- kind: domain-security
  name: Bluevine Domain Security
  slug: bluevine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bluevine
tags:
- Business Banking
- Small Business
- Fintech
- Line of Credit
- Bill Pay
- Invoicing
- Cash Flow
- Business Checking
- Open Banking
- Lending
- United States
- Aggregator Access
website: https://www.bluevine.com/
---
