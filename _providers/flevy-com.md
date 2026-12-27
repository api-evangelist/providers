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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flevy-com/well-known/flevy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flevy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flevy-com/hosts/flevy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flevy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flevy-com/vendors/flevy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flevy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flevy-com/security/flevy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flevy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flevy.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only an MCP endpoint is available.
  evidence:
  - status: 200
    url: https://flevy.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Flevy provides a marketplace for business templates, frameworks, and toolkits across strategy, operational excellence, digital transformation, and HR. It offers a searchable library of consulting resources and a subscription service (FlevyPro) for deeper access. The platform aims to help organizations accelerate planning and execution with ready‑made assets.
image: https://flevy.com/images/meta_homepage.jpg
layout: provider
modified: '2026-11-08'
name: Flevy
nav: Providers
network: true
overview: Flevy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Templates, Framework, Business, and Strategy.
random_paper: 34
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flevy-com/flevy-com-2026-12-08T205901.png
security:
- kind: domain-security
  name: Flevy Domain Security
  slug: flevy-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: flevy-com
tags:
- Marketplace
- Templates
- Framework
- Business
- Strategy
- Operational Excellence
- Digital Transformation
- Human Resources
website: https://flevy.com/
---
