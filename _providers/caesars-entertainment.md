---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/caesars-entertainment/plans/caesars-entertainment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caesars-entertainment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/caesars-entertainment/rate-limits/caesars-entertainment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/caesars-entertainment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/caesars-entertainment/finops/caesars-entertainment-finops.yml
  title: ''
  type: FinOps
  url: finops/caesars-entertainment-finops.yml
- group: auth
  href: https://artifacts.apis.io/caesars-entertainment/security/caesars-entertainment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caesars-entertainment-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/caesarsdigital
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caesars-entertainment-inc
- group: company
  title: ''
  type: Website
  url: https://www.caesars.com/corporate
- group: other
  title: ''
  type: Consumer Site
  url: https://www.caesars.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.caesars.com
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.caesars.com
- group: company
  title: ''
  type: Careers
  url: https://www.caesars.com/careers
- group: other
  title: ''
  type: Loyalty Program
  url: https://www.caesars.com/myrewards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caesars.com/myrewards/rules
- group: commercial
  href: https://artifacts.apis.io/caesars-entertainment/terms/caesars-entertainment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caesars-entertainment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caesars-entertainment/eligibility/caesars-entertainment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caesars-entertainment-eligibility.yml
created: '2026-03-21'
description: Caesars Entertainment is the largest U.S. casino-entertainment company, operating over 50 gaming facilities, hotels, restaurants, and entertainment venues across the country and internationally. The company operates the Caesars Rewards loyalty program and offers gaming, hospitality, dining, entertainment, meetings and conventions, and retail experiences.
finops:
- has_sources: true
  method: generated
  name: Caesars Entertainment Finops
  primary_unit: ''
  service_category: Hospitality / Gaming
  slug: caesars-entertainment-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caesars-entertainment.png
layout: provider
modified: '2026-07-25'
name: Caesars Entertainment
nav: Providers
network: true
overview: Caesars Entertainment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Gaming, Casinos, Resorts, and Entertainment.
plans:
- name: Caesars Entertainment Plans Pricing
  plan_count: 0
  slug: caesars-entertainment-plans-pricing
press:
- date: ''
  title: Caesars Entertainment Las Vegas Resorts Elevates Customer ...
  url: https://investor.caesars.com/news-releases/news-release-details/caesars-entertainment-las-vegas-resorts-elevates-customer
- date: ''
  title: Caesars Entertainment Posts Narrower Loss as Revenue ...
  url: https://www.wsj.com/business/earnings/caesars-entertainment-posts-narrower-loss-as-revenue-rises-a2030564
- date: ''
  title: Press Releases | Caesars Entertainment, Inc.
  url: https://investor.caesars.com/press-releases?items_per_page=25&mobile=1&page=66
- date: ''
  title: Caesars Entertainment Partners with IBM and Salesforce ...
  url: https://www.prnewswire.com/news-releases/caesars-entertainment-partners-with-ibm-and-salesforce-leveraging-technology-to-deliver-transformative-vip-experiences-300711945.html
- date: ''
  title: Caesars Entertainment Defines & Measures ROI for Test ...
  url: https://www.parasoft.com/resources/case-studies/caesars-entertainment-defines-and-measures-roi-for-test-automation/
random_paper: 29
rate_limits:
- limit_count: 0
  name: Caesars Entertainment Rate Limits
  slug: caesars-entertainment-rate-limits
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caesars-entertainment/caesars-entertainment-2026-10-11T184103.png
security:
- kind: domain-security
  name: Caesars Entertainment Domain Security
  slug: caesars-entertainment-domain-security
  summary_line: TLSv1.3 · DMARC
slug: caesars-entertainment
tags:
- Hospitality
- Gaming
- Casinos
- Resorts
- Entertainment
- Loyalty
- Company
- Fortune 500
website: https://www.caesars.com/corporate
---
