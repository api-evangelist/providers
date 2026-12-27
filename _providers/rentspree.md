---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rentspree/security/rentspree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentspree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentspree.com
- group: company
  title: ''
  type: About
  url: https://www.rentspree.com/about
- group: other
  title: ''
  type: Enterprise
  url: https://www.rentspree.com/enterprise
- group: build
  title: ''
  type: APIIntegration
  url: https://www.rentspree.com/enterprise/api-service-integration
- group: company
  title: ''
  type: MLSPartners
  url: https://www.rentspree.com/enterprise/mls
- group: company
  title: ''
  type: PropTechPartners
  url: https://www.rentspree.com/enterprise/proptech
- group: company
  title: ''
  type: BrokeragePartners
  url: https://www.rentspree.com/enterprise/brokerage
- group: company
  title: ''
  type: AssociationPartners
  url: https://www.rentspree.com/enterprise/realtor-association
- group: other
  title: ''
  type: TenantScreening
  url: https://www.rentspree.com/tenant-screening
- group: other
  title: ''
  type: RentalApplication
  url: https://www.rentspree.com/rental-application
- group: other
  title: ''
  type: RentPayments
  url: https://www.rentspree.com/collect-rent
- group: other
  title: ''
  type: ESign
  url: https://www.rentspree.com/e-sign
- group: other
  title: ''
  type: Listings
  url: https://www.rentspree.com/listing-pages
- group: other
  title: ''
  type: RentEstimate
  url: https://www.rentspree.com/rent-estimate
- group: other
  title: ''
  type: RentersInsurance
  url: https://www.rentspree.com/renters-insurance
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentspree.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.rentspree.com
- group: company
  title: ''
  type: Blog
  url: https://www.rentspree.com/blog
- group: auth
  title: ''
  type: Security
  url: https://www.rentspree.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rentspree.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentspree.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.rentspree.com/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://www.rentspree.com/contact-us
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rentspree
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rentspree
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RentSpree
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/RentSpree
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RentSpree
- group: commercial
  href: https://artifacts.apis.io/rentspree/terms/rentspree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rentspree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rentspree/privacy/rentspree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rentspree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rentspree/eligibility/rentspree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rentspree-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rentspree/ai-preferences/rentspree-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rentspree-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rentspree/data-license/rentspree-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rentspree-data-license.yml
created: '2026-05-25'
description: RentSpree is a Los Angeles-headquartered rental real estate technology platform that streamlines the long-tail rental transaction for real estate agents, landlords, property managers, and renters. Its consumer-facing product suite covers online rental applications, TransUnion-powered tenant screening (credit, background, eviction, and income verification), e-sign and lease workflows, ACH/card rent payments, AI-assisted listing pages and syndication, rent estimate, and renters insurance. RentSpree positions itself as the rental layer for the MLS and brokerage ecosystem and has built named integrations with Multiple Listing Services (Bright MLS, CRMLS, Beaches MLS, CJMLS, Florida Realtors) and PropTech partners (SkySlope, Lone Wolf, ZipLogix, C.A.R. OnlineEd). It also runs an Enterprise API Integration program for MLSs, associations, brokerages, and PropTech vendors that want to embed rental application intake and tenant screening into their own platforms — documentation is not
  publicly published; partners are onboarded through a sales/integration process with implementation quoted at as little as three weeks. There is no self-serve developer portal, no public OpenAPI specification, and no public SDK or CLI; the RentSpree GitHub org is effectively empty (only a .github org-defaults repo). RentSpree is SOC 2 Type II certified and reports more than four million agents, landlords, and renters on the platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rentspree.png
layout: provider
modified: '2026-05-25'
name: RentSpree
nav: Providers
network: true
overview: 'RentSpree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Rentals, Rental Applications, Tenant Screening, and Credit Check.


  RentSpree''s developer surface includes pricing, engineering blog, GitHub presence, YouTube channel, and 30 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rentspree/rentspree-2026-06-20T192855.png
security:
- kind: domain-security
  name: RentSpree Domain Security
  slug: rentspree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rentspree
tags:
- Real Estate
- Rentals
- Rental Applications
- Tenant Screening
- Credit Check
- Background Checks
- Eviction History
- Income Verification
- Renters Insurance
- Rent Payments
- E-Signature
- Leasing
- Listings
- MLS
- PropTech
- Brokerage
- REALTOR Association
website: https://www.rentspree.com
---
