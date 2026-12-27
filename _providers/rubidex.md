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
  href: https://artifacts.apis.io/rubidex/hosts/rubidex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rubidex-hosts.yml
- group: other
  href: https://artifacts.apis.io/rubidex/vendors/rubidex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rubidex-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rubidex/security/rubidex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubidex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-21'
  detail: The Rubidex homepage returns HTML with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://rubidex.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Rubidex is a technology company that provides a platform for managing digital assets and data exchange. The company focuses on enabling secure, scalable, and customizable solutions for enterprises to integrate and automate their workflows. Rubidex offers APIs that allow developers to access asset metadata, perform transactions, and monitor usage analytics. While detailed public documentation is limited, the platform aims to support a wide range of industries, including finance, healthcare, and logistics, by delivering robust data handling capabilities and compliance features.
layout: provider
modified: '2026-12-20'
name: Rubidex
nav: Providers
network: true
overview: Rubidex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Asset Management, and Integration.
random_paper: 35
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rubidex Domain Security
  slug: rubidex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rubidex
tags:
- Company
- Data
- Asset Management
- Integration
website: https://www.nasdaqprivatemarket.com/
---
