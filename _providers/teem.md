---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.teem.com/'', ''status'': 301, ''note'': ''declared website redirects to https://eptura.com/teem/ — a different registrable domain (teem.com -> eptura.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.teem.com/
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.eptura.com/Teem/
- group: operate
  title: ''
  type: Support
  url: https://www.teem.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.teem.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teem.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.teem.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eptura.com
- group: design
  href: https://artifacts.apis.io/teem/lifecycle/teem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teem-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/teem/security/teem-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teem-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.eptura.com/
- group: auth
  title: ''
  type: Security
  url: https://security.eptura.com/
- group: auth
  href: https://artifacts.apis.io/teem/security/teem-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teem/security/teem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teem-domain-security.yml
created: '2026-07-17'
description: Teem is a workplace and meeting-room management platform for booking conference rooms and desks, coordinating spaces, and analyzing workplace utilization. Its product surface includes EventBoard room-display scheduling, LobbyConnect visitor management, desk and space booking, calendar integrations (Office 365, Google, Exchange), mobile and desktop apps, email plugins, and workplace analytics. Originally an independent, GV-backed company (formerly EventBoard), Teem was acquired by iOFFICE and is now delivered as part of Eptura's workplace portfolio. Teem historically exposed a developer API and webhooks for custom booking and provisioning workflows; developer and API access is now managed through the Eptura customer portal and Knowledge Center.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teem.png
layout: provider
modified: '2026-07-21'
name: Teem
nav: Providers
network: true
overview: 'Teem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Meeting Rooms, Workplace, and Scheduling.


  Teem''s developer surface includes documentation, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teem/teem-2026-09-02T162715.png
security:
- kind: domain-security
  name: Teem Domain Security
  slug: teem-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Teem Vulnerability Disclosure
  slug: teem-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Teem Trust Center
  slug: teem-trust-center
  summary_line: ISO 27001, FedRAMP, GDPR
slug: teem
tags:
- Company
- Enterprise
- Meeting Rooms
- Workplace
- Scheduling
- Desk Booking
- Visitor Management
- Room Booking
- Space Management
- Facilities
website: https://www.teem.com/
---
