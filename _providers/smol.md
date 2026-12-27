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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/smol/security/smol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smol-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://smol.com/uk/stories
- group: company
  title: ''
  type: Website
  url: https://smol.com
- group: operate
  title: ''
  type: Support
  url: https://help.smolproducts.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://myaccount.smol.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smol.com/uk/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smol.com/uk/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/smol/terms/smol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smol/privacy/smol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smol/eligibility/smol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smol-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smol/data-license/smol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smol-data-license.yml
created: '2026-07-17'
description: Smol is a UK-based direct-to-consumer home-care brand founded in 2018 by Paula Quazi and Nick Green, delivering concentrated, plant-based, cruelty-free cleaning products — laundry capsules, dishwasher tablets, fabric conditioner, surface sprays and personal-care bars — on a flexible subscription that ships refills through the letterbox. The company positions itself as a sustainability challenger to legacy home-care brands, emphasizing reduced plastic, carbon and chemical load, and became a certified B Corporation in July 2022. Backed by Balderton Capital and GV, Smol operates a consumer e-commerce and subscription business; it publishes no public developer API, SDKs or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smol.png
layout: provider
modified: '2026-10-06'
name: Smol
nav: Providers
network: true
overview: 'Smol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cleaning Products, Subscription, and E-Commerce.


  Smol''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smol/smol-2026-09-02T155949.png
security:
- kind: domain-security
  name: Smol Domain Security
  slug: smol-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smol
tags:
- Company
- Consumer
- Cleaning Products
- Subscription
- E-Commerce
- Direct to Consumer
- Sustainability
- B Corp
- Household Products
website: https://smol.com
---
