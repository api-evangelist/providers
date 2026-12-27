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
- group: company
  title: ''
  type: Website
  url: https://labdoor.com
- group: company
  title: ''
  type: About
  url: https://labdoor.com/about
- group: operate
  title: ''
  type: Support
  url: https://labdoor.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://labdoor.com/account/signup
- group: start
  title: ''
  type: Login
  url: https://labdoor.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://labdoor.com/about/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://labdoor.com/about/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/labdoor
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Labdoor
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Labdoor
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/labdoor
- group: auth
  href: https://artifacts.apis.io/labdoor/security/labdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labdoor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/labdoor/llms/labdoor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labdoor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/labdoor/terms/labdoor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/labdoor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/labdoor/privacy/labdoor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/labdoor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/labdoor/eligibility/labdoor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/labdoor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/labdoor/data-license/labdoor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/labdoor-data-license.yml
created: '2026-07-17'
description: Labdoor is an independent San Francisco-based supplement testing company that buys top-selling vitamins, supplements, protein powders and energy drinks off retail shelves and online stores and sends samples to FDA-registered analytical laboratories for chemical analysis of active ingredients and potential contaminants. It grades every product on Label Accuracy, Product Purity, Nutritional Value, Ingredient Safety and Projected Efficacy, then publishes the resulting rankings, scores and expert reports for free so consumers can compare products, and it funds that testing through retail sales and through Labdoor Enterprise certification and custom-testing services sold to manufacturers. Labdoor publishes no public developer API, SDKs, developer portal or API documentation as of July 2026.
image: https://labdoor-web-cdn-prod.labdoor.com/public/images/social-share-labdoor.jpg
layout: provider
modified: '2026-07-19'
name: LabDoor
nav: Providers
network: true
overview: 'LabDoor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supplements, Health, Nutrition, and Product Testing.


  LabDoor''s developer surface includes support, signup flow, and 15 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.4
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labdoor/labdoor-2026-07-25T224412.png
security:
- kind: domain-security
  name: LabDoor Domain Security
  slug: labdoor-domain-security
  summary_line: TLSv1.2 · DMARC
slug: labdoor
tags:
- Company
- Supplements
- Health
- Nutrition
- Product Testing
- Laboratory Testing
- Consumer Safety
- Certification
- Ratings
website: https://labdoor.com
---
