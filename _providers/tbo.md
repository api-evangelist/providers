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
- group: other
  href: https://artifacts.apis.io/tbo/hosts/tbo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tbo-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.tbo.com/engagement/media/
- group: auth
  href: https://artifacts.apis.io/tbo/security/tbo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tbo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tbo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tbo.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tbo.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/tbo/terms/tbo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tbo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tbo/privacy/tbo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tbo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tbo/eligibility/tbo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tbo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tbo/data-license/tbo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tbo-data-license.yml
created: '2026-09-23'
description: TBO.com is a leading global travel distribution platform that simplifies travel business operations for agents, enterprises, and travel providers. Offering a comprehensive suite of products including hotels, packages, transfers, rail, cargo, marine, and more, TBO.com provides robust APIs that enable partners to integrate travel services, manage bookings, and expand their offerings worldwide.
image: https://www.tbo.com/img/oglogo.png
layout: provider
modified: '2026-09-23'
name: TBO.com
nav: Providers
network: true
overview: TBO.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Distribution, B2B, and Platform.
random_paper: 5
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tbo/tbo-2026-10-11T130709.png
security:
- kind: domain-security
  name: TBO.com Domain Security
  slug: tbo-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: tbo
tags:
- Travel
- Distribution
- B2B
- Platform
website: https://tbo.com/
---
