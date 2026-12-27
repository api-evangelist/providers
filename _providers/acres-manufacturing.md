---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'WebSocket streaming API onto the Foundation event bus. Two channels are documented: a real-time event streamer that pushes every event as it is collected from the floor (backed by a rolling cache of u'
  name: Foundation Event Replay API
  slug: foundation-event-replay-api
- description: First-party Bluetooth Low Energy SDK, published for iOS (Swift package) and Android (Kotlin), that lets a technology partner's mobile app talk directly to Acres BLE hardware on the casino floor. Two c
  name: AcresBLE SDK (Bluetooth Low Energy)
  slug: acresble-sdk-bluetooth-low-energy
artifact_total: 7
asyncapis:
- description: ''
  name: Acres Manufacturing Foundation Events
  slug: acres-manufacturing-foundation-events
common:
- group: auth
  href: https://artifacts.apis.io/acres-manufacturing/security/acres-manufacturing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acres-manufacturing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acresmanufacturing.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/acres4/foundation-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/acres4/foundation-documentation/blob/master/apis/event/1.4/usage.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acres4
- group: company
  title: ''
  type: Blog
  url: https://acresmanufacturing.com/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://acresmanufacturing.com/faq/
- group: operate
  title: ''
  type: Contact
  url: https://acresmanufacturing.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acresmanufacturing.com/privacy/
- group: build
  href: https://artifacts.apis.io/acres-manufacturing/packages/acres-manufacturing-packages.yml
  title: ''
  type: Packages
  url: packages/acres-manufacturing-packages.yml
- group: build
  href: https://artifacts.apis.io/acres-manufacturing/packages/acres-manufacturing-packages.yml
  title: ''
  type: SDKs
  url: packages/acres-manufacturing-packages.yml
- group: design
  href: https://artifacts.apis.io/acres-manufacturing/asyncapi/acres-manufacturing-foundation-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/acres-manufacturing-foundation-events.yml
- group: auth
  href: https://artifacts.apis.io/acres-manufacturing/authentication/acres-manufacturing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acres-manufacturing-authentication.yml
- group: design
  href: https://artifacts.apis.io/acres-manufacturing/conventions/acres-manufacturing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acres-manufacturing-conventions.yml
- group: operate
  href: https://artifacts.apis.io/acres-manufacturing/rate-limits/acres-manufacturing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acres-manufacturing-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/acres-manufacturing/lifecycle/acres-manufacturing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acres-manufacturing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/acres-manufacturing/conformance/acres-manufacturing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acres-manufacturing-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/acres-manufacturing/plans/acres-manufacturing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acres-manufacturing-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/acres-manufacturing/llms/acres-manufacturing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acres-manufacturing-llms.txt
- group: other
  href: https://artifacts.apis.io/acres-manufacturing/privacy/acres-manufacturing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acres-manufacturing-privacy-policy.yml
created: '2026-09-06'
description: 'Acres Manufacturing Company (also trading as Acres 4.0), of Las Vegas, Nevada, builds Foundation — a casino management system that connects directly to a slot machine''s SAS port and streams every gaming-floor event in real time. Foundation carries the operator''s cashless, bonusing, ticketing, loyalty and analytics products (FoundationHQ, Cashless Casino, Player Budget, Achievement Bonusing, Ticket In Bonus Out, Video Poker Analyzer, Guardian and Kai), and it is sold as an open platform: Acres publishes a Foundation App Store and gives third-party developers an event API onto the same floor data its own applications consume. The public developer surface is the Foundation Event Replay API — real-time and historical WebSocket streams of SAS 6.02 exception events, meter movements, machine info and player-card events, documented per version in the company''s own acres4 GitHub organization — plus the AcresBLE iOS and Android SDKs, which let a partner mobile app card a player in
  and fund or cash out a slot or table over Bluetooth Low Energy. Foundation communication is TLS 1.3 and Acres states its APIs require mTLS for authentication.'
image: https://acresmanufacturing.com/wp-content/uploads/2022/02/cropped-Acres_Submark_Gradient-192x192.png
layout: provider
modified: '2026-09-06'
name: Acres Manufacturing
nav: Providers
network: true
overview: 'Acres Manufacturing is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Casino Gaming, Casino Management System, Gaming Technology, Slot Machines, and Cashless Payments.


  The Acres Manufacturing catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Acres Manufacturing''s developer surface includes documentation, API reference, engineering blog, FAQ, authentication, and 15 more developer resources.'
plans:
- name: Acres Manufacturing Plans Pricing
  plan_count: 0
  slug: acres-manufacturing-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: Acres Manufacturing Rate Limits
  slug: acres-manufacturing-rate-limits
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 13.2
      score: 11.4
      weight: 0.15
    base: 32.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 40.5
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acres-manufacturing/acres-manufacturing-2026-10-11T092708.png
security:
- kind: authentication
  name: Acres Manufacturing Authentication
  slug: acres-manufacturing-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Acres Manufacturing Domain Security
  slug: acres-manufacturing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acres-manufacturing
tags:
- Casino Gaming
- Casino Management System
- Gaming Technology
- Slot Machines
- Cashless Payments
- Real-Time Data
- Event Streaming
- WebSocket
- Bluetooth Low Energy
- Loyalty and Bonusing
- Hospitality
website: https://acresmanufacturing.com
---
