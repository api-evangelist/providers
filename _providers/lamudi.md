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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/lamudi/security/lamudi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamudi-domain-security.yml
- group: company
  title: Lamudi Philippines
  type: Website
  url: https://www.lamudi.com.ph/
- group: company
  title: Lamudi Indonesia
  type: Website
  url: https://www.lamudi.co.id/
- group: company
  title: Lamudi Mexico
  type: Website
  url: https://www.lamudi.com.mx/
- group: company
  title: Lamudi Journal (Philippines)
  type: Blog
  url: https://www.lamudi.com.ph/journal/
- group: start
  title: Publish with Lamudi (agency/developer portal)
  type: SignUp
  url: https://pro.lamudi.com/?country=ph
- group: start
  title: Lamudi Pro login
  type: Login
  url: https://pro.lamudi.com/login
- group: operate
  title: Contact us (LIFULL Connect)
  type: Support
  url: https://www.lifullconnect.com/contact-us/
- group: commercial
  title: Legal notice
  type: TermsOfService
  url: https://www.lifullconnect.com/legal-notice-direct/
- group: commercial
  title: Privacy policy
  type: PrivacyPolicy
  url: https://www.lifullconnect.com/global-privacy-policy-region2/
- group: agent
  href: https://artifacts.apis.io/lamudi/llms/lamudi-ph-llms.txt
  title: llms.txt (Philippines)
  type: LLMsTxt
  url: llms/lamudi-ph-llms.txt
- group: agent
  href: https://artifacts.apis.io/lamudi/llms/lamudi-id-llms.txt
  title: llms.txt (Indonesia)
  type: LLMsTxt
  url: llms/lamudi-id-llms.txt
- group: agent
  href: https://artifacts.apis.io/lamudi/llms/lamudi-mx-llms.txt
  title: llms.txt (Mexico)
  type: LLMsTxt
  url: llms/lamudi-mx-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lamudi/terms/lamudi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lamudi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lamudi/privacy/lamudi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lamudi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lamudi/eligibility/lamudi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lamudi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lamudi/data-license/lamudi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lamudi-data-license.yml
created: '2026-07-17'
description: Lamudi is an online real estate classifieds marketplace focused exclusively on emerging markets, founded in 2013 and today operating consumer property portals in the Philippines (lamudi.com.ph), Indonesia (lamudi.co.id) and Mexico (lamudi.com.mx). The platform lets buyers, renters, sellers and landlords search and list houses, condominiums/apartments, land, commercial space and offices, filtered by geography, property group and operation (buy/rent). Search results pages carry area market statistics, interactive maps and nearby points of interest, alongside country-specific features such as Philippine foreclosures and home-loan comparison, Indonesian KPR mortgage simulators, and Mexican Infonavit-eligible listings and bank repossessions. Agencies and developers publish inventory through the pro.lamudi.com professional portal. Lamudi operates as part of LIFULL Connect, which supplies its legal notice, privacy policy and contact surface. Lamudi publishes no public developer API,
  SDK or developer portal; its notable machine-readable surface is a first-party llms.txt on each country site that documents the URL grammar of its search, new development and project pages for AI agents.
image: https://multimedia.lamudi.com/lamudi/common/images/favicon.ico
layout: provider
modified: '2026-07-19'
name: Lamudi
nav: Providers
network: true
overview: 'Lamudi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Real Estate, Property, and Classifieds.


  Lamudi''s developer surface includes engineering blog, signup flow, support, and 14 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    - mexico
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
    - southeast-asia
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lamudi/lamudi-2026-07-25T224449.png
security:
- kind: domain-security
  name: Lamudi Domain Security
  slug: lamudi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lamudi
tags:
- Company
- Marketplace
- Real Estate
- Property
- Classifieds
- Emerging Markets
- Philippines
- Indonesia
- Mexico
- Listings
website: https://www.lamudi.com.ph/
---
