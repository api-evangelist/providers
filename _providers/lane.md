---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
- group: company
  title: ''
  type: Website
  url: https://joinlane.com/
- group: other
  title: ''
  type: Application
  url: https://app.joinlane.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vts.com/
- group: design
  href: https://artifacts.apis.io/lane/lifecycle/lane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lane-lifecycle.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vts.com/privacy
- group: auth
  href: https://artifacts.apis.io/lane/security/lane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lane-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lane/llms/lane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lane-llms.txt
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/vts-activate/id1049113820
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.lane.lane
- group: other
  href: https://artifacts.apis.io/lane/privacy/lane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lane-privacy-policy.yml
created: '2026-07-17'
description: Lane is a workplace experience platform for commercial real estate, now operated as VTS Activate after VTS acquired the company. The product gives building tenants a single mobile and web app for keyless building, suite and room access, booking amenities and shared spaces such as meeting rooms, fitness studios and desks, inviting and checking in visitors, receiving building information, maintenance updates and alerts, and RSVPing to events or ordering and paying for retail and food service. Landlords and property managers use it as the tenant-facing layer over the VTS commercial real estate platform. The legal entity behind the apps is VTS LANE INC. and the joinlane.com application traffic is served by the VTS Activate platform at activate.vts.com. Lane publishes no public developer portal, API documentation, OpenAPI definition or SDKs; the product is delivered as a first-party mobile and web application backed by an internal GraphQL API.
image: https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/5b/43/73/5b437384-39a4-2b8e-602f-e9c414f30aa9/AppIcon-Lane-0-1x_U007epad-0-1-sRGB-85-220-0.png/512x512bb.jpg
layout: provider
modified: '2026-07-19'
name: Lane
nav: Providers
network: true
overview: Lane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Commercial Real Estate, PropTech, and Workplace.
random_paper: 16
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lane/lane-2026-07-25T224541.png
security:
- kind: authentication
  name: Lane Authentication
  slug: lane-authentication
  summary_line: openIdConnect · 2 schemes
- kind: domain-security
  name: Lane Domain Security
  slug: lane-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lane
tags:
- Company
- Real Estate
- Commercial Real Estate
- PropTech
- Workplace
- Tenant Experience
- Building Access
- Visitor Management
- Amenity Booking
- Mobile
website: https://joinlane.com/
---
