---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Gravito provides a consent management platform API documented at the developer portal.
  name: Gravito CMP API
  slug: gravito-cmp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gravito/plans/gravito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gravito-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gravito/changelog/gravito-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gravito-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gravito/llms/gravito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravito-llms.txt
- group: other
  href: https://artifacts.apis.io/gravito/hosts/gravito-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravito-hosts.yml
- group: other
  href: https://artifacts.apis.io/gravito/vendors/gravito-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravito-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gravito.net/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gravito.net/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gravito.net/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gravito.net/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gravito.net/Getting_started/Register/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gravito.net/
- group: auth
  href: https://artifacts.apis.io/gravito/security/gravito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravito-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gravito.net/
coverage:
  checked: '2026-11-16'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 0
    url: https://api.gravito.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Gravito provides a Google‑certified consent management platform (CMP) supporting IAB TCF, GPP and Google Consent Mode v2, plus first‑party data and traffic quality signals. Their solution includes a single script integration, white‑label options, and a data platform for audience profiling.
image: https://www.gravito.net/_astro/gravito-logo-white.CB-FtknJ_Z2ryQeg.svg
layout: provider
modified: '2026-11-16'
name: Gravito
nav: Providers
network: true
overview: 'Gravito is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Consent Management, Data Platform, Traffic Quality, First-Party Data, and Privacy.


  Gravito''s developer surface includes changelog, pricing, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Gravito Plans Pricing
  plan_count: 4
  slug: gravito-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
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
screenshot: https://apis.io/screenshots/gravito/gravito-2026-12-08T213144.png
security:
- kind: domain-security
  name: Gravito Domain Security
  slug: gravito-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravito
tags:
- Consent Management
- Data Platform
- Traffic Quality
- First-Party Data
- Privacy
website: https://gravito.net/
---
