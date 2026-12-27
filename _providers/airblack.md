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
  href: https://artifacts.apis.io/airblack/security/airblack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airblack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airblack.com/
- group: company
  title: ''
  type: About
  url: https://www.airblack.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.airblack.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.airblack.com/
- group: company
  title: ''
  type: BlogFeeds
  url: https://blog.airblack.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airblack.com/terms/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airblack.com/terms/privacypolicy
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.airblack.com/terms/refundpolicy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.airblack.com/terms/cookiepolicy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airblack
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/airblack.club/
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.airblack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Airblack-Tech
- group: build
  href: https://artifacts.apis.io/airblack/packages/airblack-packages.yml
  title: ''
  type: Packages
  url: packages/airblack-packages.yml
- group: agent
  href: https://artifacts.apis.io/airblack/llms/airblack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airblack-llms.txt
- group: other
  href: https://artifacts.apis.io/airblack/regulatory/airblack-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/airblack-regulatory-posture.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/airblack
- group: commercial
  href: https://artifacts.apis.io/airblack/terms/airblack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airblack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airblack/privacy/airblack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airblack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airblack/eligibility/airblack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airblack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airblack/ai-preferences/airblack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airblack-ai-preferences.yml
coverage:
  checked: '2026-09-19'
  detail: 'Airblack sells live makeup, beauty and culinary courses to consumers and ships no developer surface at all: api./developer./docs./app./mcp.airblack.com are all NXDOMAIN, every contract path 404s at the site''s Next.js catch-all, and the only backend it operates — service.ablck.com/new/api/, found by reading the site''s own JS chunks — is a private application service that answers every probed path with a JSON 404.'
  evidence:
  - status: 200
    url: https://www.airblack.com/
  - status: 404
    url: https://www.airblack.com/openapi.json
  - status: 404
    url: https://www.airblack.com/developers
  - status: 404
    url: https://www.airblack.com/.well-known/api-catalog
  - status: 404
    url: https://service.ablck.com/new/api/openapi.json
  - status: 200
    url: https://blog.airblack.com/feed/
  reason: no-developer-program
  state: none
created: '2026-09-19'
description: 'Airblack (Airblack Technologies Private Limited) is a Gurugram, India-based edtech company that runs an outcome-focused skilling academy for creators and micro-entrepreneurs, delivering live online makeup, beauty and culinary courses with professional certification through its website and Android/iOS app, plus a sister app, Zudo. Founded by Videt Jaiswal and backed by Info Edge Ventures and Elevation Capital (USD 5.2M Series A, 2021), it reports a community of 45,000+ students. Airblack is a consumer learning product, not a platform: it publishes no developer program, no public API documentation and no machine-readable API contract, and the backend its web app calls (service.ablck.com) is a private application service that answers every probed path with a JSON 404.'
image: https://d2i464mmj9hzgy.cloudfront.net/cloudinary/dtks0l86r/website-static-assets/Project_Website/Homepage/middleHQ_kwjdxb.webp
layout: provider
modified: '2026-09-19'
name: Airblack
nav: Providers
network: true
overview: 'Airblack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, E-Learning, Skilling, and Beauty.


  Airblack''s developer surface includes support, engineering blog, and 20 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.4
      score: 7.4
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airblack/airblack-2026-10-11T093401.png
security:
- kind: domain-security
  name: Airblack Domain Security
  slug: airblack-domain-security
  summary_line: TLSv1.2
slug: airblack
tags:
- Education
- EdTech
- E-Learning
- Skilling
- Beauty
- Makeup
- Culinary
- Creator Economy
- India
- Company
website: https://www.airblack.com/
---
