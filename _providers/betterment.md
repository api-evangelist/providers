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
api_count: 1
apis:
- description: Betterment investment and cash account data is accessible to third-party developers via the Plaid open banking aggregator. Through Plaid, developers can retrieve account balances, holdings, transactio
  name: Betterment via Plaid (Open Banking)
  slug: betterment-via-plaid-open-banking
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.betterment.com/resources/rss.xml
- group: auth
  href: https://artifacts.apis.io/betterment/security/betterment-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/betterment-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/betterment/security/betterment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.betterment.com
- group: company
  title: ''
  type: Blog
  url: https://www.betterment.com/engineering
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Betterment
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betterment/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Betterment
- group: commercial
  title: ''
  type: Pricing
  url: https://www.betterment.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://www.betterment.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.betterment.com/security/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wwws.betterment.com/app/terms/everyday
- group: auth
  title: ''
  type: DataAggregationDisclosure
  url: https://www.betterment.com/legal/data-aggregation-disclosure
- group: auth
  title: ''
  type: SecurityPage
  url: https://www.betterment.com/resources/built-two-factor-authentication-betterment-accounts/
- group: commercial
  href: https://artifacts.apis.io/betterment/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/betterment/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betterment/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  title: ''
  type: ProductPage
  url: https://www.betterment.com/work/payroll-integrations
- group: other
  href: https://artifacts.apis.io/betterment/privacy/betterment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betterment-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betterment/compliance/betterment-compliance.yml
  title: ''
  type: Attestations
  url: compliance/betterment-compliance.yml
created: 2026-06-13
description: Betterment is a robo-advisor and financial planning platform offering automated investment management, tax-loss harvesting, retirement planning, and goal-based portfolio rebalancing. Founded in 2010, Betterment serves individual investors through its Digital and Premium Advisory plans, and employers through Betterment at Work — a 401(k) plan administration product that integrates with 350+ payroll providers via a private partner API. Betterment does not offer a public developer API; third-party application developers access Betterment account data through open banking aggregators such as Plaid and BankSync. Betterment Engineering maintains an active open-source presence on GitHub, publishing internal tools for background job processing, split testing, Flutter golden testing, and Rails security.
finops:
- has_sources: true
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betterment.png
layout: provider
modified: '2026-10-06'
name: Betterment
nav: Providers
network: true
overview: 'Betterment is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robo-Advisor, Automated Investing, Financial Planning, Tax-Loss Harvesting, and Retirement Planning.


  Betterment''s developer surface includes engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 2
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 20.4
      score: 12.5
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.44
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterment/betterment-2026-06-20T173216.png
security:
- kind: domain-security
  name: Betterment Domain Security
  slug: betterment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Betterment Trust Center
  slug: betterment-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: betterment
tags:
- Robo-Advisor
- Automated Investing
- Financial Planning
- Tax-Loss Harvesting
- Retirement Planning
- Portfolio Management
- 401k
- Fintech
- Wealth Management
- Investment Rebalancing
- Open Banking
website: https://www.betterment.com
---
