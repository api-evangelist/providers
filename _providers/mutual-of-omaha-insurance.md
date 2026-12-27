---
access_model:
  confidence: medium
  label: Partner Only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://view.mutualofomaha.com/mutual-of-omaha-api-connections
  - https://www.mutualofomaha.com/about/newsroom/article/mutual-of-omaha-continues-expansion-of-api-offerings-to-streamline-benefits-administration-for-brokers-and-employers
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
- description: Mutual of Omaha's Workplace Solutions API program for group and voluntary benefits, delivered to brokers and employers through benefits administration platforms rather than a first-party developer por
  name: Mutual of Omaha Benefits Administration APIs
  slug: mutual-of-omaha-insurance-benefits-administration-apis
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/security/mutual-of-omaha-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mutual-of-omaha-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mutualofomaha.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mutualofomaha
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mutual-of-omaha
- group: operate
  title: ''
  type: Support
  url: https://www.mutualofomaha.com/support/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.mutualofomaha.com/careers/life-at-mutual/careers-blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mutualofomaha.com/legal-services/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mutualofomaha.com/legal-services/privacy-notices-and-forms
- group: company
  title: ''
  type: Newsroom
  url: https://www.mutualofomaha.com/about/newsroom/news-releases
- group: commercial
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/plans/mutual-of-omaha-insurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mutual-of-omaha-insurance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/rate-limits/mutual-of-omaha-insurance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mutual-of-omaha-insurance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/lifecycle/mutual-of-omaha-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mutual-of-omaha-insurance-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/llms/mutual-of-omaha-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mutual-of-omaha-insurance-llms.txt
- group: build
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/packages/mutual-of-omaha-insurance-packages.yml
  title: ''
  type: Packages
  url: packages/mutual-of-omaha-insurance-packages.yml
- group: design
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/components/mutual-of-omaha-insurance-components.yml
  title: ''
  type: Components
  url: components/mutual-of-omaha-insurance-components.yml
- group: commercial
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/terms/mutual-of-omaha-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mutual-of-omaha-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/privacy/mutual-of-omaha-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mutual-of-omaha-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/eligibility/mutual-of-omaha-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mutual-of-omaha-insurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mutual-of-omaha-insurance/data-license/mutual-of-omaha-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mutual-of-omaha-insurance-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: 'Mutual of Omaha markets three production APIs (Plan Setup, Evidence of Insurability, Enrollment) but ships them only as pre-built connections inside partner benefits-administration platforms — ADP Workforce Now, bswift, Employee Navigator and PlanSource — with no first-party developer site of any kind: developer.mutualofomaha.com and apis.mutualofomaha.com have no DNS record, and the only public API page is a marketing overview at view.mutualofomaha.com with a "find out here" contact form and no reference, base URL or spec.'
  evidence:
  - status: 200
    url: https://view.mutualofomaha.com/mutual-of-omaha-api-connections
  - status: 0
    url: https://developer.mutualofomaha.com/
  - status: 403
    url: https://api.mutualofomaha.com/
  - status: 404
    url: https://api.mutualofomaha.com/openapi.json
  - status: 404
    url: https://www.mutualofomaha.com/.well-known/api-catalog
  reason: marketplace-only
  state: gated
created: '2026-03-21'
description: Mutual of Omaha is a Fortune 500 mutual insurance and financial services company headquartered in Omaha, Nebraska, providing life, disability, dental, vision, critical illness, accident and long-term care insurance, Medicare supplement and Medicare Advantage plans, annuities, retirement services, mortgage lending and investment products to individuals, employers and groups across the United States. Its Workplace Solutions unit runs an API integration program for group and voluntary benefits — Plan Setup, Evidence of Insurability and Enrollment — but those APIs are delivered through benefits administration platform partners such as ADP Workforce Now, bswift, Employee Navigator and PlanSource rather than through a public developer portal, and no machine-readable contract is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mutual-of-omaha-insurance.png
layout: provider
modified: '2026-08-28'
name: Mutual of Omaha
nav: Providers
network: true
overview: 'Mutual of Omaha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Medicare, Employee Benefits, and Benefits Administration.


  Mutual of Omaha''s developer surface includes support, engineering blog, and 17 more developer resources.'
plans:
- name: Mutual of Omaha Plans Pricing
  plan_count: 0
  slug: mutual-of-omaha-insurance-plans-pricing
press:
- date: ''
  title: Mutual of Omaha and bswift Streamline EOI for Employers
  url: https://www.businesswire.com/news/home/20250708122444/en/Mutual-of-Omaha-and-bswift-Streamline-EOI-for-Employers
- date: ''
  title: Mutual of Omaha Board Approves Reorganization as ...
  url: https://news.ambest.com/newscontent.aspx?refnum=265274&altsrc=23
- date: ''
  title: Homebot Partners with Fortune 500 Lender Mutual of ...
  url: https://www.prnewswire.com/news-releases/homebot-partners-with-fortune-500-lender-mutual-of-omaha-mortgage-to-transform-client-engagement-beyond-the-closing-table-302575614.html
- date: ''
  title: Mutual of Omaha Elevates Customer Engagement with ...
  url: https://www.mutualofomaha.com/about/newsroom/article/mutual-of-omaha-elevates-customer-engagement-with-acxiom-designed-intelligence-solution
- date: ''
  title: Mutual of Omaha eyes 2026 completion for reorganization ...
  url: https://www.spglobal.com/market-intelligence/en/news-insights/research/2025/10/mutual-of-omaha-eyes-2026-completion-for-reorganization-plan
random_paper: 18
rate_limits:
- limit_count: 0
  name: Mutual of Omaha Rate Limits
  slug: mutual-of-omaha-insurance-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mutual-of-omaha-insurance/mutual-of-omaha-insurance-2026-10-11T111333.png
security:
- kind: domain-security
  name: Mutual of Omaha Domain Security
  slug: mutual-of-omaha-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mutual-of-omaha-insurance
tags:
- Insurance
- Life Insurance
- Medicare
- Employee Benefits
- Benefits Administration
- Group Insurance
- Financial Services
- Annuities
- Disability Insurance
- Dental Insurance
website: https://www.mutualofomaha.com
---
