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
api_count: 2
apis:
- description: Provides alternative credit data and risk management solutions.
  name: Alternative Credit API
  slug: alternative-credit-api
- description: API for verifying bank account information.
  name: Bank Account Verification API
  slug: bank-account-verification-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/microbiltcorporation/vendors/microbiltcorporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microbiltcorporation-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/microbiltcorporation/plans/microbiltcorporation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microbiltcorporation-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/microbiltcorporation/hosts/microbiltcorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microbiltcorporation-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.microbilt.com/legal-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.microbilt.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.microbilt.com/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.microbilt.com/
- group: auth
  href: https://artifacts.apis.io/microbiltcorporation/security/microbiltcorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microbiltcorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.microbilt.com
coverage:
  checked: '2026-12-16'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found.
  evidence:
  - status: 404
    url: https://api.microbilt.com/openapi.json
  - status: 404
    url: https://developer.microbilt.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: MicroBilt Corporation provides alternative credit data and risk management solutions for lenders, businesses, and investigators. Their platform offers a suite of APIs delivering real‑time credit, identity, and background information, enabling customers to make informed decisions, comply with regulations, and streamline loan origination, fraud detection, and tenant screening processes.
layout: provider
modified: '2026-12-15'
name: MicroBilt
nav: Providers
network: true
overview: 'MicroBilt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Data, Risk Management, Financial Services, and Background Checks.


  MicroBilt''s developer surface includes getting-started guide, documentation, and 7 more developer resources.'
plans:
- name: MicroBilt Plans Pricing
  plan_count: 6
  slug: microbiltcorporation-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MicroBilt Domain Security
  slug: microbiltcorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microbiltcorporation
tags:
- Company
- Credit Data
- Risk Management
- Financial Services
- Background Checks
website: https://www.microbilt.com
---
