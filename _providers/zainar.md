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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Private, credential-gated REST API for the ZaiNar Wi-Fi location cloud. Clients authenticate with a username/password to obtain a bearer token, then trigger and manage locates against tracker and anch
  name: ZaiNar Location Platform API
  slug: zainar-location-platform-api
artifact_total: 4
asyncapis:
- description: ''
  name: Zainar Event Surface
  slug: zainar-event-surface
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zainar/locate-latency-measurement-script/issues
- group: company
  title: ''
  type: Website
  url: https://zainartech.com/
- group: company
  title: ''
  type: Blog
  url: https://zainartech.com/news
- group: operate
  title: ''
  type: Support
  url: https://zps.support.zainartech.com/servicedesk/customer/portals
- group: operate
  title: ''
  type: Contact
  url: https://zainartech.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zainar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zainar
- group: company
  title: ''
  type: Twitter
  url: https://x.com/zainartech
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/zainar_stock/
- group: auth
  href: https://artifacts.apis.io/zainar/authentication/zainar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zainar-authentication.yml
- group: design
  href: https://artifacts.apis.io/zainar/conventions/zainar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zainar-conventions.yml
- group: design
  href: https://artifacts.apis.io/zainar/lifecycle/zainar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zainar-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/zainar/security/zainar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zainar-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zainar/llms/zainar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zainar-llms.txt
- group: build
  href: https://artifacts.apis.io/zainar/packages/zainar-packages.yml
  title: ''
  type: Packages
  url: packages/zainar-packages.yml
- group: other
  href: https://artifacts.apis.io/zainar/asyncapi/zainar-event-surface.yml
  title: ''
  type: StreamingEndpoint
  url: asyncapi/zainar-event-surface.yml
created: '2026-08-02'
description: ZaiNar is a Positioning, Navigation and Timing (PNT) company that turns existing wireless networks into a sensing system. Its patented digital signal processing achieves sub-nanosecond time synchronization across commodity radios, which yields sub-meter 3D positioning for any device that emits a radio signal — indoors, outdoors, through walls and around corners — with no reliance on GPS/GNSS, cameras or additional device power. ZaiNar works across frequencies and known wireless protocols (Wi-Fi, 5G/SRS, IoT radios) and is deployed today in healthcare equipment tracking, construction site and safety-zone monitoring, and coordinated autonomous operations. The company emerged from nine years of stealth in February 2026 with more than $100M raised and a $1B+ valuation, and opened a Tokyo office in April 2026. Location data is delivered to customers through a private, credential-gated REST and real-time WebSocket platform; ZaiNar publishes no public developer portal, OpenAPI definition
  or SDKs as of this profiling pass.
image: https://zainartech.com/zainar-logo.png
layout: provider
modified: '2026-08-02'
name: ZaiNar
nav: Providers
network: true
overview: 'ZaiNar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location, Positioning, Navigation, and Timing.


  The ZaiNar catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ZaiNar''s developer surface includes engineering blog, support, authentication, and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 21.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zainar/zainar-2026-09-02T171438.png
security:
- kind: authentication
  name: ZaiNar Authentication
  slug: zainar-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: ZaiNar Domain Security
  slug: zainar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zainar
tags:
- Company
- Location
- Positioning
- Navigation
- Timing
- Wireless
- Real-Time Location
- Asset Tracking
- IoT
- Physical AI
website: https://zainartech.com/
---
