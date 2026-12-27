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
  href: https://artifacts.apis.io/plumbed/hosts/plumbed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plumbed-hosts.yml
- group: other
  href: https://artifacts.apis.io/plumbed/vendors/plumbed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plumbed-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plumbed/security/plumbed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumbed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plumbed.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.plumbed.io/aboutus.html
- group: operate
  title: ''
  type: Support
  url: https://www.plumbed.io/contact.html
coverage:
  checked: '2026-10-18'
  detail: OpenAPI files queried at common endpoints returned 404, and no documentation host was identified.
  evidence:
  - status: 404
    url: https://api.plumbed.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Plumbed.io provides AI‑assisted enterprise integration solutions, offering a modern iPaaS platform that leverages artificial intelligence to automate data mapping, reduce integration costs, and accelerate time‑to‑value for businesses. Their platform supports EDI modernization, marketplace integrations, and composable SaaS workflows, positioning itself as a next‑generation middleware solution for digital commerce and customer support.
layout: provider
modified: '2026-10-18'
name: Plumbed.io
nav: Providers
network: true
overview: 'Plumbed.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Artificial Intelligence, iPaaS, and Middleware.


  Plumbed.io''s developer surface includes documentation, support, and 4 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plumbed/plumbed-2026-11-03T141324.png
security:
- kind: domain-security
  name: Plumbed.io Domain Security
  slug: plumbed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plumbed
tags:
- Company
- Integration
- Artificial Intelligence
- iPaaS
- Middleware
website: https://plumbed.io/
---
