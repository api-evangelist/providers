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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/globalfoundries/well-known/globalfoundries-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globalfoundries-well-known.yml
- group: other
  href: https://artifacts.apis.io/globalfoundries/hosts/globalfoundries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalfoundries-hosts.yml
- group: other
  href: https://artifacts.apis.io/globalfoundries/vendors/globalfoundries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globalfoundries-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gf.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gf.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://gf.com/news-and-events/news/
- group: other
  title: ''
  type: Leadership
  url: https://gf.com/about-gf/leadership/
- group: company
  title: ''
  type: Blog
  url: https://gf.com/news-and-events/blog/
- group: auth
  href: https://artifacts.apis.io/globalfoundries/security/globalfoundries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalfoundries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gf.com
- group: commercial
  href: https://artifacts.apis.io/globalfoundries/terms/globalfoundries-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/globalfoundries-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/globalfoundries/privacy/globalfoundries-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/globalfoundries-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/globalfoundries/eligibility/globalfoundries-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/globalfoundries-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/globalfoundries/data-license/globalfoundries-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/globalfoundries-data-license.yml
created: '2026-10-13'
description: GlobalFoundries is a leading semiconductor foundry providing advanced manufacturing services for a wide range of technologies, including high-performance, power-efficient, and feature-rich solutions. The company serves diverse markets such as aerospace, automotive, data center, IoT, and mobile devices, offering technologies like FinFET, FD-SOI, advanced packaging, and quantum solutions. GlobalFoundries operates multiple fabs worldwide, supporting customers from design to production.
image: https://assets.gf.com/image/328833518282/image_huvicqfe4h30f9n8eu8dci4f2v/-B1920-FWEBP
layout: provider
modified: '2026-10-13'
name: GlobalFoundries
nav: Providers
network: true
overview: 'GlobalFoundries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Foundry, Manufacturing, and Technology.


  GlobalFoundries'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/globalfoundries/globalfoundries-2026-11-03T132845.png
security:
- kind: domain-security
  name: GlobalFoundries Domain Security
  slug: globalfoundries-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: globalfoundries
tags:
- Company
- Semiconductors
- Foundry
- Manufacturing
- Technology
website: https://gf.com
---
