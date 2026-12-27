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
- group: agent
  href: https://artifacts.apis.io/qarunbook-com/llms/qarunbook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qarunbook-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/qarunbook-com/well-known/qarunbook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qarunbook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qarunbook-com/hosts/qarunbook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qarunbook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qarunbook-com/vendors/qarunbook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qarunbook-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qarunbook-com/security/qarunbook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qarunbook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qarunbook.com/
- group: docs
  title: ''
  type: Documentation
  url: https://qarunbook.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://qarunbook.com/api/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://qarunbook.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qarunbook.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qarunbook.com/terms
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are rendered client‑side JavaScript and no machine‑readable OpenAPI, GraphQL or AsyncAPI spec could be retrieved.
  evidence:
  - status: 200
    url: https://replays.qarunbook.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Qarunbook provides a simplified, AI‑assisted testing platform that helps teams create clear test plans, execute them collaboratively, and track results. It offers AI‑generated test steps, integrates with popular development tools, and supports web, Android, and iOS applications. The service aims to reduce the time spent on planning tests while ensuring comprehensive coverage and easy follow‑up on issues.
layout: provider
modified: '2026-11-22'
name: qarunbook
nav: Providers
network: true
overview: 'qarunbook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  qarunbook''s developer surface includes documentation, API reference, pricing, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: qarunbook Domain Security
  slug: qarunbook-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qarunbook-com
tags:
- Company
website: https://qarunbook.com/
---
