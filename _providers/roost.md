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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://getroost.com/
- group: operate
  title: ''
  type: Support
  url: https://support.getroost.com/
- group: company
  title: ''
  type: Blog
  url: https://getroost.com/press/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getroost.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getroost.com/privacy-statement/
- group: auth
  href: https://artifacts.apis.io/roost/security/roost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roost-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/roost/terms/roost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roost/privacy/roost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roost/eligibility/roost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roost-eligibility.yml
created: '2026-07-17'
description: Roost is a Sunnyvale, California home-telematics company that helps property and casualty insurance carriers modernize homeowners and commercial insurance with smart, in-home sensors and monitoring. Its Protection360 commercial loss-prevention service and Security360 white-label home-security bundle detect water leaks, extreme temperatures, and smoke-alarm events, delivering real-time alerts and risk data to insurers, property owners, and third parties. Roost partners with dozens of top P&C carriers, but does not publish a public developer API or developer portal; integrations are arranged directly with its engineering team.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roost.png
layout: provider
modified: '2026-07-21'
name: Roost
nav: Providers
network: true
overview: 'Roost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Telematics.


  Roost''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roost/roost-2026-09-02T154120.png
security:
- kind: domain-security
  name: Roost Domain Security
  slug: roost-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: roost
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Telematics
- Smart Home
- IoT
- Property Insurance
- Loss Prevention
website: https://getroost.com/
---
