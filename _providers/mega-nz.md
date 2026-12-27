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
  href: https://artifacts.apis.io/mega-nz/hosts/mega-nz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mega-nz-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mega.nz/terms
- group: operate
  title: ''
  type: Support
  url: https://mega.nz/help
- group: auth
  title: ''
  type: Security
  url: https://mega.nz/security
- group: build
  title: ''
  type: SDKs
  url: https://mega.nz/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mega.nz/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://mega.nz/corporate/media
- group: auth
  href: https://artifacts.apis.io/mega-nz/security/mega-nz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mega-nz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mega.nz/
- group: commercial
  href: https://artifacts.apis.io/mega-nz/terms/mega-nz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mega-nz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mega-nz/privacy/mega-nz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mega-nz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mega-nz/eligibility/mega-nz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mega-nz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mega-nz/ai-preferences/mega-nz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mega-nz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mega-nz/data-license/mega-nz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mega-nz-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mega.nz/
  reason: no-developer-program
  state: none
created: '2026-10-27'
description: 'MEGA is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://cms2.mega.nz/b41537c0eae056cfe5ab05902fca322b.png
layout: provider
modified: '2026-10-27'
name: MEGA
nav: Providers
network: true
overview: 'MEGA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  MEGA''s developer surface includes support and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 32.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/mega-nz/mega-nz-2026-11-03T135445.png
security:
- kind: domain-security
  name: MEGA Domain Security
  slug: mega-nz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mega-nz
tags:
- Company
website: https://mega.nz/
---
