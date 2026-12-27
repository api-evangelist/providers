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
- group: agent
  href: https://artifacts.apis.io/icabbi/llms/icabbi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icabbi-llms.txt
- group: other
  href: https://artifacts.apis.io/icabbi/hosts/icabbi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icabbi-hosts.yml
- group: other
  href: https://artifacts.apis.io/icabbi/vendors/icabbi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icabbi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://icabbi.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icabbi.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.icabbi.com/login
- group: other
  title: ''
  type: Leadership
  url: https://icabbi.com/team/ohad-noy/
- group: company
  title: ''
  type: Blog
  url: https://icabbi.com/blog/
- group: auth
  href: https://artifacts.apis.io/icabbi/security/icabbi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icabbi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icabbi.com/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://api.icabbi.com/openapi.yaml
  - status: 404
    url: https://api.icabbi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: iCabbi provides a comprehensive taxi dispatch platform that enables fleet operators to manage rides, drivers, and passengers through a suite of cloud‑based tools. The company offers modules for dispatch, driver apps, passenger apps, AI‑driven routing, and business solutions, serving taxi and mobility services worldwide. With a focus on reliability and integration, iCabbi powers thousands of taxis across multiple markets.
image: https://icabbi.com/wp-content/uploads/2022/06/icabbi-mobile-app.png
layout: provider
modified: '2026-11-16'
name: iCabbi
nav: Providers
network: true
overview: 'iCabbi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Taxi Dispatch, Fleet Management, NEMT, and Voice AI.


  iCabbi''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 17.9
      score: 8.1
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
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
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icabbi/icabbi-2026-12-08T215749.png
security:
- kind: domain-security
  name: iCabbi Domain Security
  slug: icabbi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icabbi
tags:
- Taxi Dispatch
- Fleet Management
- NEMT
- Voice AI
website: https://icabbi.com/
---
