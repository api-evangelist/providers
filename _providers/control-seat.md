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
  href: https://artifacts.apis.io/control-seat/security/control-seat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/control-seat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.controlseat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.controlseat.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.controlseat.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.controlseat.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.controlseat.com/updates
- group: operate
  href: https://artifacts.apis.io/control-seat/changelog/control-seat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/control-seat-changelog.yml
- group: agent
  href: https://artifacts.apis.io/control-seat/llms/control-seat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/control-seat-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.controlseat.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.controlseat.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:founders@controlseat.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.controlseat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.controlseat.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.controlseat.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.controlseat.com/contact
- group: commercial
  href: https://artifacts.apis.io/control-seat/terms/control-seat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/control-seat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/control-seat/privacy/control-seat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/control-seat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/control-seat/eligibility/control-seat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/control-seat-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/control-seat/data-license/control-seat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/control-seat-data-license.yml
created: '2026-07-17'
description: Control Seat is an AI-native industrial systems integrator building a modern replacement for legacy SCADA (Supervisory Control and Data Acquisition) platforms such as Ignition, WinCC, and FactoryTalk. It designs, builds, deploys, and runs the full industrial control stack, from PLC programming (Allen-Bradley, Siemens, Beckhoff) and HMI/SCADA operator screens to OT/IT networking, historians, and analytics, on a single unified platform. The product connects to field devices over OPC UA and MQTT (Sparkplug B), integrates with AVEVA PI, Ignition, and standard SQL/time-series databases (PostgreSQL, MySQL, InfluxDB, Prometheus) plus REST APIs, and streams 10k+ tags per second at sub-100ms latency. AI-native features let operators generate control screens in seconds, run anomaly detection and forecasting, and query the historian in plain English. Enterprise capabilities include SSO, SCIM, role-based access control, and audit logs, with deployment on managed cloud or self-hosted on-premises.
  Founded in 2025 by Jack Grodnick and Warren Shepard, Control Seat is based in San Francisco and backed by Y Combinator (Summer 2026).
image: https://www.controlseat.com/ControlSeatFavicon.PNG
layout: provider
modified: '2026-07-18'
name: Control Seat
nav: Providers
network: true
overview: 'Control Seat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SCADA, Industrial, Monitoring, and Workflow Automation.


  Control Seat''s developer surface includes documentation, API reference, changelog, engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/control-seat/control-seat-2026-07-25T210343.png
security:
- kind: domain-security
  name: Control Seat Domain Security
  slug: control-seat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: control-seat
tags:
- Company
- SCADA
- Industrial
- Monitoring
- Workflow Automation
- Manufacturing
- Analytics
- Real-Time
- IoT
- Historian
website: https://www.controlseat.com/
---
