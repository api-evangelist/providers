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
  href: https://artifacts.apis.io/zipline/security/zipline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zipline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zipline.com
- group: other
  title: ''
  type: Safety
  url: https://www.zipline.com/safety
- group: other
  title: ''
  type: Impact
  url: https://www.zipline.com/impact
- group: company
  title: ''
  type: Newsroom
  url: https://www.zipline.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.zipline.com/careers
- group: commercial
  title: ''
  type: Privacy
  url: https://www.zipline.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zipline.com/terms-of-service
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/flyzipline
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zipline
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@flyzipline
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/flyzipline
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/flyzipline
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@flyzipline
- group: commercial
  href: https://artifacts.apis.io/zipline/terms/zipline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zipline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zipline/privacy/zipline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zipline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zipline/eligibility/zipline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zipline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zipline/ai-preferences/zipline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zipline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zipline/data-license/zipline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zipline-data-license.yml
created: '2026-05-25'
description: 'Zipline is a South San Francisco–headquartered autonomous logistics company operating the world''s largest commercial drone delivery network, with more than two million customer deliveries flown across the United States, Rwanda, Ghana, Nigeria, Kenya, Côte d''Ivoire, and Japan. Zipline designs, builds, and operates two end-to-end aircraft platforms: Platform 1 (P1, "Sparrow"), a long-range fixed-wing aircraft that launches from a catapult, parachutes payloads from altitude, and is used primarily for national-scale healthcare logistics — delivering blood products, vaccines, medicines, and lab samples to hospitals and clinics — and Platform 2 (P2), a short-range hybrid VTOL aircraft with an autonomous tethered "droid" delivery vehicle that lowers packages from a hovering aircraft directly to a designated point on the ground, enabling precision quick-commerce delivery from restaurants, retailers, pharmacies, and hospitals. Zipline''s customer roster includes Walmart, OhioHealth,
  Michigan Medicine, Cleveland Clinic, Mayo Clinic Florida, MultiCare, Sweetgreen, GNC, Jet''s Pizza, the governments of Rwanda, Ghana, Nigeria, and Kenya, and Japan''s Toyota Tsusho, with the P2 platform actively scaling across the Dallas–Fort Worth Metroplex, Pea Ridge (AR), and expanding into Houston and Phoenix in 2026. The company also operates one of the largest civil autonomous aviation stacks in the world — proprietary detect-and-avoid, route planning, weather, fleet operations, and flight-control software — and in 2025 received the first-ever FAA Part 135 BVLOS (beyond-visual-line-of-sight) operational approval permitting drone package delivery without visual observers. Zipline is a privately held company; its revenue model is drone-as-a-service contracts with healthcare systems, retailers, restaurant brands, and governments. There is no public developer API, SDK, OpenAPI/AsyncAPI specification, GitHub organization, status page, changelog, or self-service developer portal — integrations
  with customer systems (order management, EHR, WMS, dispatch) are delivered as managed enterprise integrations rather than as a public programmable API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zipline.png
layout: provider
modified: '2026-05-25'
name: Zipline
nav: Providers
network: true
overview: 'Zipline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drones, Autonomous Aircraft, Drone Delivery, Unmanned Aerial Systems, and Autonomous Logistics.


  Zipline''s developer surface includes privacy policy, YouTube channel, and 17 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zipline/zipline-2026-06-20T201921.png
security:
- kind: domain-security
  name: Zipline Domain Security
  slug: zipline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zipline
tags:
- Drones
- Autonomous Aircraft
- Drone Delivery
- Unmanned Aerial Systems
- Autonomous Logistics
- Last Mile Delivery
- Quick Commerce
- Healthcare Logistics
- Medical Delivery
- Blood Delivery
- Vaccine Delivery
- Retail Delivery
- Restaurant Delivery
- Aviation
- BVLOS
- Detect And Avoid
- VTOL
- Robotics
- Hardware
website: https://www.zipline.com
---
