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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.liveaction.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liveaction.com/
- group: operate
  title: ''
  type: Support
  url: https://customerportal.liveaction.com/s/login/
- group: company
  title: ''
  type: Blog
  url: https://www.liveaction.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liveaction.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liveaction.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.liveaction.com/
- group: operate
  title: LiveNX 25.2.0 New Features
  type: ChangeLog
  url: https://docs.liveaction.com/LiveNX/LiveNX%2025.2.0%20New%20Features/LiveNX%2025.2.0%20New%20Features.1.01
- group: auth
  href: https://artifacts.apis.io/liveaction/authentication/liveaction-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liveaction-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liveaction/security/liveaction-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveaction-domain-security.yml
- group: design
  href: https://artifacts.apis.io/liveaction/conventions/liveaction-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liveaction-conventions.yml
- group: operate
  href: https://artifacts.apis.io/liveaction/changelog/liveaction-changelog.yml
  title: LiveAction changelog artifact
  type: ChangeLog
  url: changelog/liveaction-changelog.yml
- group: agent
  href: https://artifacts.apis.io/liveaction/llms/liveaction-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveaction-llms.txt
- group: commercial
  href: https://artifacts.apis.io/liveaction/terms/liveaction-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liveaction-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liveaction/eligibility/liveaction-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liveaction-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/liveaction/data-license/liveaction-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liveaction-data-license.yml
created: '2026-07-17'
description: LiveAction is a network observability and intelligence platform that provides visibility and monitoring across physical, virtual, cloud, and SD-WAN infrastructure. Its product family includes LiveNX (network performance monitoring using flow, API, SNMP, and cloud telemetry), LiveWire (network forensics and packet capture), LiveSP (monitoring for service providers), and Omnipeek (protocol analyzer), alongside AI-driven operations offerings. LiveAction's products expose product-embedded REST APIs authenticated with API tokens for automation and integration; there is no public hosted developer API or OpenAPI specification, as the APIs run on customer-operated deployments and the reference is served in-product. LiveAction is part of BlueCat Networks and a portfolio company of Insight Partners.
image: https://www.liveaction.com/wp-content/themes/wp-liveaction/assets/images/favicon.png
layout: provider
modified: '2026-07-20'
name: LiveAction
nav: Providers
network: true
overview: 'LiveAction is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Monitoring, Network Observability, Network Performance Monitoring, and Packet Capture.


  LiveAction''s developer surface includes documentation, support, engineering blog, changelog, authentication, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.8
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveaction/liveaction-2026-07-25T225348.png
security:
- kind: authentication
  name: LiveAction Authentication
  slug: liveaction-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: LiveAction Domain Security
  slug: liveaction-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LiveAction Trust Center
  slug: liveaction-trust-center
  summary_line: trust center published
slug: liveaction
tags:
- Company
- Network Monitoring
- Network Observability
- Network Performance Monitoring
- Packet Capture
- Network Forensics
- SD-WAN
- Telemetry
website: https://www.liveaction.com/
---
