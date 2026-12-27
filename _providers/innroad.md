---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/innroad/security/innroad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innroad-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/innroad-inc
- group: company
  title: ''
  type: Website
  url: https://www.innroad.com/
- group: commercial
  href: https://artifacts.apis.io/innroad/plans/innroad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/innroad-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.innroad.com/feed/
created: '2026-07-03'
description: innRoad is a cloud-based hotel property management system (PMS) that bundles PMS, a direct booking engine, and a channel manager (OTA distribution to Expedia, Booking.com, Airbnb, and others) into one platform, built for independent hotels, boutique properties, and small hotel management companies. innRoad also offers 40+ pre-built partner connections - point-of-sale (Lightspeed, Oracle Hospitality, Squirrel, Positouch, Uniwell), door locks (RemoteLock, Saflok, ONITY), guest messaging (Akia), accounting (M3, Inn-Flow), and in-house payment processing (innRoad Payments) - that are toggled on inside the application. innRoad does NOT publish a public, self-service developer API. There is no developer portal, no public API reference, no OpenAPI definition, and no documented WebSocket or webhook API as of this cataloging; every listed integration is a pre-built, partner-gated connection rather than an open surface a third-party developer can register for and call.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/innroad.png
layout: provider
modified: '2026-07-03'
name: innRoad
nav: Providers
network: true
overview: 'innRoad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotel PMS, Property Management, Booking Engine, and Channel Manager.


  innRoad''s developer surface includes engineering blog and 4 more developer resources.'
plans:
- name: innRoad Plans Pricing
  plan_count: 3
  slug: innroad-plans-pricing
random_paper: 27
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innroad/innroad-2026-07-25T222515.png
security:
- kind: domain-security
  name: innRoad Domain Security
  slug: innroad-domain-security
  summary_line: TLSv1.3 · DMARC
slug: innroad
tags:
- Hospitality
- Hotel PMS
- Property Management
- Booking Engine
- Channel Manager
- Revenue Management
- Independent Hotels
- Partner Integrations
website: https://www.innroad.com/
---
