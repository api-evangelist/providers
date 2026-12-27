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
api_count: 1
apis:
- description: Private Structured Training API for approved partners, not publicly documented.
  name: Zwift Structured Training API
  slug: zwift-structured-training-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.zwift.com/en_us/terms-of-service-HJt7VBYyH
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.zwift.com/en_us/privacy-policy-HJbPL8Rl8
- group: agent
  href: https://artifacts.apis.io/zwift/llms/zwift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zwift-llms.txt
- group: other
  href: https://artifacts.apis.io/zwift/hosts/zwift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zwift-hosts.yml
- group: build
  href: https://artifacts.apis.io/zwift/integrations/zwift-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zwift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zwift/vendors/zwift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zwift-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.zwift.com/create-account
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zwift.com/video/how-to-running/runpod-setup
- group: auth
  href: https://artifacts.apis.io/zwift/security/zwift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zwift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zwift.com
- group: other
  title: ''
  type: HowItWorks
  url: https://www.zwift.com/how-it-works
- group: build
  title: ''
  type: Cycling
  url: https://www.zwift.com/eu/cycling
- group: other
  title: ''
  type: Running
  url: https://www.zwift.com/eu/running
- group: other
  title: ''
  type: Shop
  url: https://www.zwift.com/eu/shop
- group: other
  title: ''
  type: ZwiftRide
  url: https://www.zwift.com/eu/ride
- group: other
  title: ''
  type: CompanionApp
  url: https://www.zwift.com/eu/companion
- group: other
  title: ''
  type: Events
  url: https://www.zwift.com/eu/events
- group: other
  title: ''
  type: Racing
  url: https://www.zwift.com/eu/racing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zwift.com/eu/pricing
- group: other
  title: ''
  type: ThirdPartyPlatforms
  url: https://support.zwift.com/en_us/zwift-and-third-party-platforms-SypU0LdVr
- group: learn
  title: ''
  type: StructuredTrainingAPI
  url: https://www.dcrainmaker.com/2024/04/structured-training-interesting.html
- group: operate
  title: ''
  type: DeveloperContact
  url: mailto:developers@zwift.com
- group: operate
  title: ''
  type: Support
  url: https://support.zwift.com
- group: operate
  title: ''
  type: Status
  url: https://status.zwift.com
- group: operate
  title: ''
  type: Forums
  url: https://forums.zwift.com
- group: company
  title: ''
  type: Careers
  url: https://www.zwift.com/eu/careers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Zwift
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/GoZwift
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/gozwift
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Zwift
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zwift
- group: other
  title: ''
  type: ZwiftInsider
  url: https://zwiftinsider.com
- group: other
  title: ''
  type: ZwiftPower
  url: https://zwiftpower.com
coverage:
  detail: Structured Training API requires approved partner authentication, no public docs.
  evidence:
  - status: 200
    url: https://www.dcrainmaker.com/2024/04/structured-training-interesting.html
  reason: auth-required
  state: gated
created: '2026-05-25'
description: Zwift is a Long Beach, California online fitness company that operates a multiplayer indoor cycling and running platform combining stationary smart trainers and bikes with a 3D virtual-world game client. Riders and runners use a smart trainer, smart bike (such as the in-house Zwift Ride), treadmill, or pod to drive an avatar through fictional worlds (Watopia, Makuri Islands) and licensed real-world routes, joining structured workouts, group rides, races, training plans, and 24/7 events alongside a global community of more than a million members. The platform pairs with smart trainers and heart-rate monitors over Bluetooth and ANT+, and the Zwift Companion mobile app provides in-game messaging, ride control, and route discovery. Zwift does not operate a general public developer portal, OpenAPI reference, or open-source SDK. Its developer surface is limited to a private, application-only Structured Training API for approved training partners (TrainingPeaks, TrainerRoad, Wahoo
  SYSTM, JOIN Cycling and similar coaching platforms) that lets external workout builders push custom workouts into a rider's Zwift account, plus one-way activity-export connections to Strava, TrainingPeaks, Garmin Connect, MapMyRide, MapMyRun, Adidas Running, Technogym, Fitbit, Wahoo, Apple Health, and Withings. There is no public REST surface, OAuth client registration, or partner self-service available to general developers — third-party tools (community libraries, ZwiftPower, Sauce for Zwift) interact with Zwift via reverse-engineered private endpoints, not a sanctioned API. Zwift is a paid consumer subscription business; revenue comes from monthly memberships and hardware sales (Zwift Ride, Zwift Cog, Zwift Click, Zwift Play).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zwift.png
layout: provider
modified: '2026-05-25'
name: Zwift
nav: Providers
network: true
overview: 'Zwift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cycling, Running, Indoor Cycling, Smart Trainers, and Fitness.


  Zwift''s developer surface includes signup flow, getting-started guide, pricing, support, status page, GitHub presence, and 27 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zwift/zwift-2026-06-20T202015.png
security:
- kind: domain-security
  name: Zwift Domain Security
  slug: zwift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zwift
tags:
- Cycling
- Running
- Indoor Cycling
- Smart Trainers
- Fitness
- Online Fitness
- Virtual Training
- Esports
- Structured Training
- Workouts
- Multiplayer
- Gamified Fitness
- Wearables
- Consumer Subscription
website: https://www.zwift.com
---
