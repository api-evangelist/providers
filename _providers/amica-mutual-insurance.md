---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
api_count: 1
apis:
- description: Amica Mutual Insurance provides a full range of personal insurance products including auto, home, life, condo, renters, marine, motorcycle, umbrella, and flood insurance. The company does not currentl
  name: Amica Mutual Insurance Website
  slug: website
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/amica-mutual-insurance/finops/amica-mutual-insurance-finops.yml
  title: ''
  type: FinOps
  url: finops/amica-mutual-insurance-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.amica.com/
- group: auth
  href: https://artifacts.apis.io/amica-mutual-insurance/security/amica-mutual-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amica-mutual-insurance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/amica-mutual-insurance/llms/amica-mutual-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amica-mutual-insurance-llms.txt
- group: design
  href: https://artifacts.apis.io/amica-mutual-insurance/conformance/amica-mutual-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amica-mutual-insurance-conformance.yml
- group: build
  href: https://artifacts.apis.io/amica-mutual-insurance/packages/amica-mutual-insurance-packages.yml
  title: ''
  type: Packages
  url: packages/amica-mutual-insurance-packages.yml
- group: operate
  href: https://artifacts.apis.io/amica-mutual-insurance/rate-limits/amica-mutual-insurance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amica-mutual-insurance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amica-mutual-insurance/plans/amica-mutual-insurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amica-mutual-insurance-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.amica.com/en/about-us/media-center.html
- group: start
  title: ''
  type: Login
  url: https://www.amica.com/customers/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amica.com/en/quote.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amicamutual
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amica.com/en/privacy-security/website-privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amica.com/en/terms-conditions.html
- group: operate
  title: ''
  type: Support
  url: https://www.amica.com/en/customer-service/contact-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amica-mutual-insurance-company
- group: other
  href: https://artifacts.apis.io/amica-mutual-insurance/privacy/amica-mutual-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amica-mutual-insurance-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: Amica's own site map enumerates the entire public site — products, claims, billing, legal, careers — and contains no developer, API, integration or partner page; the only programmatic surface is the authenticated consumer portal at /customers, which robots.txt disallows and which ships no published contract.
  evidence:
  - status: 200
    url: https://www.amica.com/en/sitemap.html
  - status: 404
    url: https://www.amica.com/openapi.json
  - status: 404
    url: https://www.amica.com/.well-known/api-catalog
  - status: 404
    url: https://www.amica.com/llms.txt
  - status: 200
    url: https://github.com/amicamutual
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Amica Mutual Insurance, founded in 1907, is a mutual insurance company providing automobile, homeowners, condo, renters, life, marine, motorcycle, umbrella liability, flood, and small business insurance to customers across the United States. As a mutual company, Amica is owned by its policyholders and known for award-winning customer service and competitive pricing through bundling discounts.
features:
- description: Comprehensive automobile insurance coverage including collision, comprehensive, liability, medical payments, and uninsured motorist protection with roadside assistance.
  name: Auto Insurance
- description: Homeowners insurance including Platinum Choice Home policy providing up to 30% additional dwelling coverage, personal property, and liability protection.
  name: Home Insurance
- description: Term life, whole life, and universal life insurance products plus annuities for retirement income planning.
  name: Life Insurance
- description: Condominium insurance covering personal property, liability, and loss assessment for condo owners.
  name: Condo Insurance
- description: Renters insurance protecting personal property and providing liability coverage for apartment and home renters.
  name: Renters Insurance
- description: Personal umbrella liability insurance providing additional liability coverage above auto and home policy limits.
  name: Umbrella Insurance
- description: Boat and watercraft insurance for pleasure craft, sailboats, and personal watercraft.
  name: Marine Insurance
- description: Flood insurance coverage for homes and personal property in flood-prone areas.
  name: Flood Insurance
- description: Commercial insurance solutions for small businesses including property, liability, and business owner policies.
  name: Small Business Insurance
- description: 24/7 online account management, mobile app access, claim reporting and tracking, and policy management tools.
  name: Digital Account Management
finops:
- has_sources: true
  method: generated
  name: Amica Mutual Insurance Finops
  primary_unit: ''
  service_category: Insurance
  slug: amica-mutual-insurance-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amica-mutual-insurance.png
integrations:
- description: Referral network connecting policyholders with pre-screened contractors for home repair and restoration after covered losses.
  name: Contractor Connection
- description: 24/7 roadside assistance service integration for towing, battery jump-starts, flat tire changes, and fuel delivery.
  name: Roadside Assistance Network
layout: provider
modified: '2026-09-02'
name: Amica Mutual Insurance
nav: Providers
network: true
overview: 'Amica Mutual Insurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Auto Insurance, Home Insurance, Life Insurance, and Mutual Insurance.


  Amica Mutual Insurance''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Amica Mutual Insurance Plans Pricing
  plan_count: 0
  slug: amica-mutual-insurance-plans-pricing
press:
- date: ''
  title: Amica Mutual Insurance Joins HOVER and CoreLogic to ...
  url: https://iconoutlook.com/amica-mutual-insurance-joins-hover-and-corelogic-to-transform-underwriting-inspections/
- date: ''
  title: Amica Mutual Insurance Company Delivers Outstanding ...
  url: https://www.businesswire.com/news/home/20250319522296/en/Amica-Mutual-Insurance-Company-Delivers-Outstanding-Customer-Care-with-Strategy-One
- date: ''
  title: Amica Mutual Insurance Company News Monitoring
  url: https://insurance.einnews.com/news/amica-mutual-insurance-company
- date: ''
  title: Insurer Expands AI to Assess Climate Risk
  url: https://rethinking65.com/insurer-expands-ai-to-assess-climate-risk/
- date: ''
  title: Amica Mutual Insurance Expands Partnership With ZestyAI ...
  url: https://www.prnewswire.com/news-releases/amica-mutual-insurance-expands-partnership-with-zestyai-to-enhance-property-risk-assessment-in-the-face-of-increasing-climate-risks-302208765.html
random_paper: 29
rate_limits:
- limit_count: 0
  name: Amica Mutual Insurance Rate Limits
  slug: amica-mutual-insurance-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 14.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 14.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amica-mutual-insurance/amica-mutual-insurance-2026-06-20T171928.png
security:
- kind: domain-security
  name: Amica Mutual Insurance Domain Security
  slug: amica-mutual-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amica-mutual-insurance
tags:
- Insurance
- Auto Insurance
- Home Insurance
- Life Insurance
- Mutual Insurance
- Personal Insurance
- Financial Services
use_cases:
- description: Protect against vehicle damage, accidents, theft, and liability with comprehensive auto insurance and roadside assistance.
  name: Auto Coverage
- description: Insure homes against damage from fire, storms, theft, and other perils with flexible coverage options including extended replacement cost.
  name: Home Protection
- description: Combine multiple insurance policies (auto, home, life) for premium discounts and simplified policy management through a single insurer.
  name: Policy Bundling
- description: Secure family financial protection and retirement income planning with term, whole life, and annuity products.
  name: Life Insurance Planning
- description: Protect personal assets from large liability claims exceeding standard policy limits with umbrella insurance coverage.
  name: Liability Protection
- description: File, track, and manage insurance claims 24/7 through online portal, mobile app, or dedicated claims representatives.
  name: Claims Management
website: https://www.amica.com/
---
