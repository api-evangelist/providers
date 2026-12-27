---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.b2x.com
- group: other
  title: ''
  type: Company
  url: https://www.b2x.com/#company
- group: company
  title: ''
  type: Careers
  url: https://b2x.jobs.personio.com/#jobs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.b2x.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.b2x.com/legal-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/b2x-care-solutions/
- group: auth
  href: https://artifacts.apis.io/b2x/security/b2x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/b2x-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/b2x/terms/b2x-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/b2x-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/b2x/privacy/b2x-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/b2x-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/b2x/data-license/b2x-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/b2x-data-license.yml
created: '2026-07-17'
description: B2X is a Munich-founded hardware lifecycle orchestration company that manages the complete service journey of electronic devices for global brands and operators — from warehousing, staging and onsite deployment through customer support, maintenance and repair, returns management, refurbishment and recycling. Its proprietary B2XONE platform combines ONE Connect (self-service customer portals with track & trace and appointment booking), ONE Service (operations management for repair, warehouse, inventory and logistics) and ONE Analytics (real-time KPIs and predictive insights), delivered through a network of 155+ certified service partners across 25+ countries. B2X serves mobile and consumer electronics, retail automation, B2B/enterprise and mission-critical segments. As of this profile, B2X does not publish a public API, developer portal, or SDKs.
image: https://www.b2x.com/hubfs/B2X%20Logo%20320x320-4.png
layout: provider
modified: '2026-07-18'
name: B2X
nav: Providers
network: true
overview: B2X is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware Lifecycle Management, After-Sales Service, Reverse Logistics, and Device Management.
random_paper: 28
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/b2x/b2x-2026-07-25T202144.png
security:
- kind: domain-security
  name: B2X Domain Security
  slug: b2x-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: b2x
tags:
- Company
- Hardware Lifecycle Management
- After-Sales Service
- Reverse Logistics
- Device Management
- Repair Services
- Consumer Electronics
- Retail Automation
- Field Service Management
website: https://www.b2x.com
---
