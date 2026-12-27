---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
- description: Procurement REST API (Tipalti Procurement, formerly Approve.com) for syncing purchase orders between an external system and Tipalti. Exposes GET purchase-order and Update purchase-order operations. JS
  name: Approve.com Procurement REST API
  slug: approvecom-procurement-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://approve.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tipalti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.tipalti.com/hc/en-us/articles/11026416890647-Developer-Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://help.tipalti.com/hc/en-us/articles/30718248220823-Procurement-REST-API-documentation
- group: auth
  href: https://artifacts.apis.io/approvecom/authentication/approvecom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/approvecom-authentication.yml
- group: start
  href: https://artifacts.apis.io/approvecom/sandbox/approvecom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/approvecom-sandbox.yml
- group: design
  href: https://artifacts.apis.io/approvecom/conventions/approvecom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/approvecom-conventions.yml
- group: auth
  href: https://artifacts.apis.io/approvecom/security/approvecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/approvecom-domain-security.yml
created: '2026-07-17'
description: Approve.com is a cloud-based procurement platform founded in 2019 in Israel that lets businesses stand up a proper purchase-order process quickly, streamlining purchase requisitions, multi-step approvals, real-time budgets, and vendor onboarding with real-time spend controls and insights. Tipalti acquired Approve.com in April 2021 and now operates it as Tipalti Procurement (Tipalti Approve). Its Procurement REST API is still served from the approve.com domain (production https://triggers.approve.com, sandbox https://triggers.sandbox.approve.com), authenticating with an x-api-key header and exchanging JSON with ISO 8601 dates; the purchase-orders API exposes GET and Update purchase-order operations so an external system can stay in sync with Tipalti.
layout: provider
modified: '2026-07-18'
name: Approve.com
nav: Providers
network: true
overview: 'Approve.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Purchase Orders, Spend Management, and Accounts Payable.


  Approve.com''s developer surface includes documentation, API reference, authentication, sandbox, and 4 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/approvecom/approvecom-2026-07-25T200843.png
security:
- kind: authentication
  name: Approve.com Authentication
  slug: approvecom-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Approve.com Domain Security
  slug: approvecom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: approvecom
tags:
- Company
- Procurement
- Purchase Orders
- Spend Management
- Accounts Payable
- Vendor Management
- Finance
- Approvals
- B2B
website: https://approve.com/
---
