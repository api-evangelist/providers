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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zoox/security/zoox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoox/security/zoox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zoox.com
- group: company
  title: ''
  type: AboutUs
  url: https://zoox.com/company/
- group: company
  title: ''
  type: Newsroom
  url: https://zoox.com/journal/
- group: other
  title: ''
  type: Safety
  url: https://zoox.com/safety/
- group: other
  title: ''
  type: Technology
  url: https://zoox.com/vehicle/
- group: other
  title: ''
  type: HowToRide
  url: https://zoox.com/how-to-ride
- group: other
  title: ''
  type: WhereToRide
  url: https://zoox.com/where-to-ride
- group: other
  title: ''
  type: App
  url: https://zoox.com/app
- group: operate
  title: ''
  type: Support
  url: https://zoox.com/support
- group: company
  title: ''
  type: Careers
  url: https://zoox.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zoox.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zoox.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zoox
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/zoox
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@zoox
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/zoox
- group: commercial
  href: https://artifacts.apis.io/zoox/terms/zoox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zoox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zoox/eligibility/zoox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zoox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zoox/ai-preferences/zoox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zoox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zoox/data-license/zoox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zoox-data-license.yml
created: '2026-05-23'
description: Zoox is an Amazon subsidiary developing a purpose-built, bidirectional, symmetrical robotaxi vehicle designed from the ground up for autonomous ride-hailing rather than retrofitted from a conventional car. The vehicle carries up to four riders in a carriage-style seating layout, has no steering wheel or pedals, and is engineered for dense urban operation. Zoox provides the autonomous driving stack, the vehicle hardware, and a consumer ride-hail app. Commercial robotaxi service has launched in Las Vegas and San Francisco, with expansion announced for Austin, Miami, Atlanta, and Los Angeles. Acquired by Amazon in 2020, Zoox does not publish a public developer API or open research dataset; its public surface is product, ride-experience, and safety content. This profile captures the company surface for API Evangelist reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoox.png
layout: provider
modified: '2026-05-23'
name: Zoox
nav: Providers
network: true
overview: 'Zoox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Vehicles, Robotaxi, Purpose-Built Vehicle, Ride Hailing, and Amazon.


  Zoox''s developer surface includes support, YouTube channel, and 20 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zoox/zoox-2026-06-20T201952.png
security:
- kind: domain-security
  name: Zoox Domain Security
  slug: zoox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoox Vulnerability Disclosure
  slug: zoox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoox
tags:
- Autonomous Vehicles
- Robotaxi
- Purpose-Built Vehicle
- Ride Hailing
- Amazon
- Self-Driving
website: https://zoox.com
---
