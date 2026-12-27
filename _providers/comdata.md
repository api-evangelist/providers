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
  href: https://artifacts.apis.io/comdata/hosts/comdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/comdata/vendors/comdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comdata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comdata.com/terms-of-use/
- group: company
  title: ''
  type: Newsroom
  url: https://www.comdata.com/resources/news/
- group: auth
  href: https://artifacts.apis.io/comdata/security/comdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comdata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comdata.com/
coverage:
  checked: '2026-11-15'
  detail: The provider’s website serves only JavaScript‑rendered pages; no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.comdata.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Comdata provides payment and fleet management solutions for commercial transportation, offering fuel cards, permits, tax services, and technology platforms that help fleets reduce costs and improve efficiency. With over 55 years of experience, Comdata serves small to large fleets across North America, integrating financial services and telematics to streamline operations.
layout: provider
modified: '2026-11-15'
name: Comdata
nav: Providers
network: true
overview: Comdata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fleet Management, Fuel Services, and Technology.
random_paper: 9
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Comdata Domain Security
  slug: comdata-domain-security
  summary_line: TLSv1.3 · DMARC
slug: comdata
tags:
- Company
- Payments
- Fleet Management
- Fuel Services
- Technology
website: https://comdata.com/
---
