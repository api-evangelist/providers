---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- description: Ann Taylor's affiliate program enables publishers and content creators to earn commissions on sales generated through affiliate links to anntaylor.com. Available through affiliate networks including F
  name: Ann Taylor Affiliate Program
  slug: ann-taylor-affiliate-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ann/plans/ann-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ann-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ann/rate-limits/ann-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ann-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ann/finops/ann-finops.yml
  title: ''
  type: FinOps
  url: finops/ann-finops.yml
- group: other
  title: Ascena Retail Group
  type: ParentCompany
  url: https://apis.io/providers/ascena-retail-group/
- group: auth
  href: https://artifacts.apis.io/ann/security/ann-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ann-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ann-taylor-inc
- group: company
  title: Ann Taylor Website
  type: Website
  url: https://www.anntaylor.com/
- group: company
  title: LOFT Website
  type: Website
  url: https://www.loft.com/
- group: company
  title: KnitWell Group Website
  type: Website
  url: https://www.knitwellgroup.com/
- group: other
  title: Ann Taylor Affiliate Program via FlexOffers
  type: AffiliateProgram
  url: https://www.flexoffers.com/affiliate-programs/ann-taylor-affiliate-program/
- group: company
  title: KnitWell Group Careers
  type: Jobs
  url: https://jobs.knitwellgroup.com/
- group: operate
  title: Ann Taylor Customer Service
  type: Support
  url: https://www.anntaylor.com/customer-service
- group: commercial
  title: Ann Taylor Privacy Policy
  type: PrivacyPolicy
  url: https://www.anntaylor.com/ann-privacy/
- group: commercial
  title: Ann Taylor Terms of Use
  type: TermsOfService
  url: https://www.anntaylor.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/ann/llms/ann-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/ann-llms.txt
- group: other
  href: https://artifacts.apis.io/ann/eligibility/ann-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ann-eligibility.yml
coverage:
  checked: '2026-09-02'
  detail: ANN Inc. is a women's apparel retailer (Ann Taylor, LOFT) held by KnitWell Group under Sycamore Partners; its only programmable surface is an affiliate program whose link, feed and reporting APIs belong to FlexOffers and CJ Affiliate, and full STEP 0b contract discovery found no first-party spec — api.anntaylor.com and developer.anntaylor.com do not resolve at all, while www.anntaylor.com and www.loft.com are Salesforce Commerce Cloud storefronts that answer HTTP 200 with the same storefront shell for every path including /openapi.json, /graphql, /llms.txt and a control path that cannot exist.
  evidence:
  - status: 0
    url: https://api.anntaylor.com/openapi.json
  - status: 0
    url: https://developer.anntaylor.com/
  - status: 200
    url: https://www.anntaylor.com/openapi.json
  - status: 200
    url: https://www.anntaylor.com/.well-known/ann-negative-control-7f3ab91c.json
  - status: 404
    url: https://www.knitwellgroup.com/.well-known/api-catalog
  - status: 404
    url: https://www.knitwellgroup.com/openapi.json
  - status: 200
    url: https://www.loft.com/graphql
  reason: not-a-software-company
  state: none
created: '2026-03-23'
description: ANN Inc. is the former parent company of Ann Taylor and LOFT, specialty retailers of women's apparel, shoes, and accessories. ANN Inc. was acquired by Ascena Retail Group in 2015 and subsequently sold to Sycamore Partners in December 2020 for $540 million, alongside Lane Bryant and Lou & Grey brands. The brands now operate under KnitWell Group (formerly Premium Apparel LLC), a Sycamore Partners holding company that also owns Talbots. Ann Taylor and LOFT offer affiliate programs for digital publishers.
finops:
- has_sources: true
  method: generated
  name: ANN Inc. Finops
  primary_unit: ''
  service_category: Affiliate Marketing
  slug: ann-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ann.png
layout: provider
modified: '2026-09-02'
name: ANN Inc.
nav: Providers
network: true
overview: 'ANN Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ann Taylor, Fashion, Knit Well, LOFT, and Lou And Grey.


  ANN Inc.''s developer surface includes support and 15 more developer resources.'
plans:
- name: ANN Inc. Plans Pricing
  plan_count: 1
  slug: ann-plans-pricing
press:
- date: ''
  title: The case for placing AI at the heart of digitally robust ...
  url: https://www.brookings.edu/articles/the-case-for-placing-ai-at-the-heart-of-digitally-robust-financial-regulation/
- date: ''
  title: Department of War's Artificial Intelligence-First Agenda
  url: https://www.hklaw.com/en/insights/publications/2026/02/department-of-wars-ai-first-agenda-a-new-era-for-defense-contractors
- date: ''
  title: Exploring Artificial Intelligence and the Future of Primary Care
  url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11237194/
- date: ''
  title: Incyte Launches The Unseen Journey to Elevate ...
  url: https://investor.incyte.com/news-releases/news-release-details/incyte-launches-unseen-journey-elevate-hidden-impact
- date: ''
  title: How Artificial Intelligence is Powering Education with Dr. Ann ...
  url: https://www.youtube.com/watch?v=2h3LcP7IAiQ
random_paper: 37
rate_limits:
- limit_count: 1
  name: ANN Inc. Rate Limits
  slug: ann-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ann/ann-2026-06-20T172011.png
security:
- kind: domain-security
  name: ANN Inc. Domain Security
  slug: ann-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: ann
tags:
- Ann Taylor
- Fashion
- Knit Well
- LOFT
- Lou And Grey
- Retail
- Sycamore Partners
- Women's Apparel
website: https://www.anntaylor.com/
---
