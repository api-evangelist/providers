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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/xipdrive-api/well-known/xipdrive-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xipdrive-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/xipdrive-api/hosts/xipdrive-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xipdrive-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/xipdrive-api/vendors/xipdrive-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xipdrive-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xipdrive.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://xipdrive.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xipdrive.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://xipdrive.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.xipdrive.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.xipdrive.com/docs/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/xipdrive-api/security/xipdrive-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xipdrive-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xipdrive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xipdrive.com/docs/
coverage:
  checked: '2026-12-15'
  detail: 'Identity guard (roadmap#1203): the record names XipDrive API, but the body the pass wrote describes a different business -- the recorded name ''XipDrive API'' was replaced with ''XipHub Inc.'', which shares nothing with it'
  evidence:
  - status: null
    url: https://xipdrive.com/
  reason: domain-reassigned
  state: none
created: '2026-12-14'
description: 'XipDrive API is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-14'
name: XipDrive API
nav: Providers
network: true
overview: 'XipDrive API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  XipDrive API''s developer surface includes support, pricing, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 5
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 26.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XipDrive API Domain Security
  slug: xipdrive-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xipdrive-api
tags:
- Company
website: https://xipdrive.com/
---
