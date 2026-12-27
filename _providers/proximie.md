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
- group: company
  title: ''
  type: Blog
  url: https://www.proximie.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.proximie.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://proximie.github.io/sdk-docs
- group: docs
  title: ''
  type: Documentation
  url: https://proximie.github.io/sdk-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://proximie.github.io/sdk-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Proximie
- group: auth
  title: ''
  type: Compliance
  url: https://www.proximie.com/development-partners
- group: build
  href: https://artifacts.apis.io/proximie/packages/proximie-packages.yml
  title: ''
  type: Packages
  url: packages/proximie-packages.yml
- group: build
  href: https://artifacts.apis.io/proximie/packages/proximie-packages.yml
  title: ''
  type: SDKs
  url: packages/proximie-packages.yml
- group: design
  href: https://artifacts.apis.io/proximie/conformance/proximie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proximie-conformance.yml
- group: design
  href: https://artifacts.apis.io/proximie/lifecycle/proximie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proximie-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/proximie/llms/proximie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proximie-llms.txt
- group: auth
  href: https://artifacts.apis.io/proximie/security/proximie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proximie-domain-security.yml
created: '2026-07-17'
description: Proximie is a health-tech company building a cloud platform it describes as the operating system for intelligent operating rooms, connecting surgical teams, medical devices, and data for remote telementoring, telesurgery, session recording, and AI-powered surgical insights across 500+ facilities in 50 countries. For developers, Proximie ships a pre-release C++ SDK (media streaming and session management, with an internal REST layer) and runs a Development Partners program that lets OEMs and medtech companies embed real-time connectivity, secure data routing, and white-label collaboration into their own devices. Proximie also open-sources WebRTC/Janus tooling (jarust, janus-mobile-sdk). Backed by SoftBank Vision Fund.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proximie.png
layout: provider
modified: '2026-10-06'
name: Proximie
nav: Providers
network: true
overview: 'Proximie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Surgery, Telehealth, and Medical Devices.


  Proximie''s developer surface includes engineering blog, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 17.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proximie/proximie-2026-09-02T152249.png
security:
- kind: domain-security
  name: Proximie Domain Security
  slug: proximie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proximie
tags:
- Company
- Health Tech
- Surgery
- Telehealth
- Medical Devices
- WebRTC
- SDK
- Media Streaming
website: https://www.proximie.com
---
