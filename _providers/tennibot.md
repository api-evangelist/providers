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
  type: Blog
  url: https://www.tennibot.com/blog/
- group: auth
  href: https://artifacts.apis.io/tennibot/security/tennibot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tennibot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tennibot.com/
- group: operate
  title: ''
  type: FAQ
  url: https://www.tennibot.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.tennibot.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tennibot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tennibot.com/privacy
- group: commercial
  href: https://artifacts.apis.io/tennibot/terms/tennibot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tennibot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tennibot/privacy/tennibot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tennibot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tennibot/eligibility/tennibot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tennibot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tennibot/ai-preferences/tennibot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tennibot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tennibot/data-license/tennibot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tennibot-data-license.yml
created: '2026-07-17'
description: Tennibot builds AI-powered ball machines and autonomous ball collectors for tennis, pickleball, and padel. Its flagship Partner ball machine and Rover ball collector use computer vision and robotics to deliver realistic drills and eliminate manual ball pickup, controlled through the Tennibot mobile app for iOS and Android. The company, based in Auburn, Alabama and backed by Techstars, sells direct-to-consumer hardware; it ships a companion mobile app but does not publish a public developer API, SDK, or documentation. This profile is maintained in the API Evangelist network as a company record; no external API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tennibot.png
layout: provider
modified: '2026-10-06'
name: Tennibot
nav: Providers
network: true
overview: 'Tennibot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Computer Vision, Sports Technology, and Tennis.


  Tennibot''s developer surface includes engineering blog, FAQ, support, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tennibot/tennibot-2026-09-02T163103.png
security:
- kind: domain-security
  name: Tennibot Domain Security
  slug: tennibot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tennibot
tags:
- Company
- Robotics
- Computer Vision
- Sports Technology
- Tennis
- Pickleball
- Padel
- Consumer Hardware
- Mobile App
website: https://tennibot.com/
---
