---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Sheetlabs API allows turning spreadsheets into RESTful endpoints. Documentation is at the developer portal.
  name: Sheetlabs API
  slug: sheetlabs-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sheetlabs/plans/sheetlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sheetlabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sheetlabs/changelog/sheetlabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sheetlabs-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sheetlabs/authentication/sheetlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sheetlabs-authentication.yml
- group: other
  href: https://artifacts.apis.io/sheetlabs/hosts/sheetlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sheetlabs-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sheetlabs.com/privacy
- group: auth
  href: https://artifacts.apis.io/sheetlabs/security/sheetlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheetlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sheetlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.sheetlabs.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://sheetlabs.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://sheetlabs.com/contact
- group: other
  href: https://artifacts.apis.io/sheetlabs/privacy/sheetlabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sheetlabs-privacy-policy.yml
created: '2026-10-21'
description: Sheetlabs enables users to turn Excel and Google Sheets into powerful APIs without any code. Their platform provides a no‑code interface to expose spreadsheet data as RESTful endpoints, supporting authentication, rate limits, and webhook notifications. It targets developers and businesses seeking to quickly create data APIs from existing spreadsheets, offering a hosted solution with documentation, pricing, and support.
layout: provider
modified: '2026-10-21'
name: Sheetlabs
nav: Providers
network: true
overview: 'Sheetlabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Spreadsheets, and Integration.


  Sheetlabs'' developer surface includes changelog, authentication, documentation, pricing, support, and 6 more developer resources.'
plans:
- name: Sheetlabs Plans Pricing
  plan_count: 5
  slug: sheetlabs-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 19.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sheetlabs/sheetlabs-2026-11-03T143115.png
security:
- kind: authentication
  name: Sheetlabs Authentication
  slug: sheetlabs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sheetlabs Domain Security
  slug: sheetlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sheetlabs
tags:
- Company
- No-Code
- Spreadsheets
- Integration
website: https://sheetlabs.com/
---
