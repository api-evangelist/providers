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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/doorstep/security/doorstep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doorstep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doorstep.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.doorstep.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.doorstep.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.doorstep.ai/iOS/install
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doorstep-ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@doorstep.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doorstep.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doorstep.ai/privacy
- group: build
  title: ''
  type: Packages
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/packages/doorstep-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/packages/doorstep-packages.yml
- group: auth
  title: ''
  type: Authentication
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/authentication/doorstep-authentication.yml
- group: design
  title: ''
  type: Conventions
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/conventions/doorstep-conventions.yml
- group: design
  title: ''
  type: Lifecycle
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/lifecycle/doorstep-lifecycle.yml
- group: auth
  title: ''
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/security/doorstep-domain-security.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/doorstep/refs/heads/main/llms/doorstep-llms.txt
- group: commercial
  href: https://artifacts.apis.io/doorstep/terms/doorstep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doorstep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doorstep/privacy/doorstep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doorstep-privacy-policy.yml
created: '2026-07-17'
description: 'Doorstep (doorstep.ai) is an indoor precision-tracking platform for last-mile delivery. Its patent-pending Dropoff SDK runs on a delivery driver''s smartphone and uses sensor fusion to detect delivery events indoors — parking location, building entrance, elevator or staircase, floor level, and the final doorstep — even in GPS-degraded environments where satellite positioning fails. The platform gives delivery operators and support teams building-level visibility to reduce delivery failures and refund fraud (which the company estimates costs the industry over ten billion dollars a year), measure timing metrics such as parking duration, guide drivers to precise waypoints, and surface operational performance gaps. The Dropoff SDK ships for React Native, Flutter, Capacitor, native iOS, and native Android, works on 99% of mainstream devices, and integrates in four touchpoints: set the API key, request permissions, start delivery tracking, mark the drop-off, and stop tracking. Doorstep
  raised an $8M seed round led by Canaan Partners in September 2025 and its system is live across most U.S. states.'
image: https://website-images.doorstep.ai/v2/mobile-logo.svg
layout: provider
modified: '2026-07-18'
name: Doorstep
nav: Providers
network: true
overview: 'Doorstep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Last Mile Delivery, Indoor Positioning, and Location Tracking.


  Doorstep''s developer surface includes documentation, getting-started guide, support, authentication, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doorstep/doorstep-2026-07-25T212303.png
security:
- kind: authentication
  name: Doorstep Authentication
  slug: doorstep-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Doorstep Domain Security
  slug: doorstep-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doorstep
tags:
- Company
- Delivery
- Last Mile Delivery
- Indoor Positioning
- Location Tracking
- Mobile SDK
- Delivery Tracking
- Fraud Prevention
- Proof of Delivery
website: https://www.doorstep.ai
---
