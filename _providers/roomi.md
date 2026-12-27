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
  url: https://roomiapp.com/
- group: company
  title: ''
  type: Blog
  url: https://roomiapp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://roomiapp.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roomiapp.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roomiapp.com/legal
- group: auth
  href: https://artifacts.apis.io/roomi/security/roomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/roomi/terms/roomi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roomi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roomi/eligibility/roomi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roomi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roomi/ai-preferences/roomi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roomi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roomi/data-license/roomi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roomi-data-license.yml
created: '2026-07-17'
description: Roomi is a consumer roommate- and room-rental matching platform that connects verified renters looking for roommates with people posting available rooms, sublets, spare rooms, and monthly rentals across more than 200 cities. The service offers a searchable listing experience with filters for amenities, duration, and property type, roommate verification and ID/background checks, an in-app booking and messaging system, and a safety-check service. Roomi is delivered primarily through free iOS and Android mobile apps and a web experience built on Bubble.io, monetized through premium features such as background checks and listing boosts. It exposes no public developer API, developer portal, SDK, or documentation; this profile was added to the API Evangelist network as a portfolio-company lead of DCM Ventures.
image: https://23b4d640964e3d924b540388bada03d0.cdn.bubble.io/cdn-cgi/image/w=,h=,f=auto,dpr=1,fit=contain/f1671607919659x391386461595229800/Roomi%20r%20logo.png
layout: provider
modified: '2026-07-21'
name: Roomi
nav: Providers
network: true
overview: 'Roomi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Real Estate, Rentals, and Roommates.


  Roomi''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roomi/roomi-2026-09-02T154118.png
security:
- kind: domain-security
  name: Roomi Domain Security
  slug: roomi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roomi
tags:
- Company
- Consumer
- Real Estate
- Rentals
- Roommates
- Marketplace
- Mobile
website: https://roomiapp.com/
---
