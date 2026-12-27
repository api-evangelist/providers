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
  href: https://artifacts.apis.io/retirable/hosts/retirable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/retirable-hosts.yml
- group: other
  href: https://artifacts.apis.io/retirable/vendors/retirable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/retirable-vendors.yml
- group: build
  href: https://artifacts.apis.io/retirable/packages/retirable-packages.yml
  title: ''
  type: SDKs
  url: packages/retirable-packages.yml
- group: build
  href: https://artifacts.apis.io/retirable/packages/retirable-packages.yml
  title: ''
  type: Packages
  url: packages/retirable-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://retirable.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://retirable.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/retirable/security/retirable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retirable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://retirable.com/
coverage:
  checked: '2026-12-20'
  detail: Retirable provides a retirement planning platform but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://retirable.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Retirable provides a modern retirement planning platform that combines fiduciary advisory, dynamic financial planning, and guaranteed income solutions. It aims to give retirees control, peace of mind, and identity theft insurance while offering personalized investment strategies and ongoing expert care.
image: https://retirable.com/featured/homepage-featured.png
layout: provider
modified: '2026-12-20'
name: Retirable
nav: Providers
network: true
overview: Retirable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retirement, Financial Services, Advisory, Planning, and Identity Protection.
random_paper: 34
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Retirable Domain Security
  slug: retirable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: retirable
tags:
- Retirement
- Financial Services
- Advisory
- Planning
- Identity Protection
website: https://retirable.com/
---
