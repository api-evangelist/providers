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
api_count: 1
apis:
- description: EOI Space provides satellite imagery API (no public machine‑readable spec found).
  name: EOI Space API
  slug: eoi-space-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eoi.space/privacy-policy/
- group: other
  href: https://artifacts.apis.io/eoi-space/hosts/eoi-space-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eoi-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/eoi-space/vendors/eoi-space-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eoi-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eoi-space/security/eoi-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eoi-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eoi.space/
coverage:
  checked: '2026-12-21'
  detail: The provider's website offers API information but no public OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 0
    url: https://api.eoi.space/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: EOI Space provides ultra‑high‑resolution (15 cm) satellite imagery from a low‑Earth orbit constellation, delivering real‑time, taskable earth‑intelligence data. Their platform offers flexible tasking, secure access, and a public‑library option, empowering customers with actionable insights for security, disaster response, and commercial applications.
image: https://eoi.space/wp-content/uploads/2022/03/EOI-Image1-1.jpg
layout: provider
modified: '2026-12-01'
name: EOI Space
nav: Providers
network: true
overview: EOI Space is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite, Imagery, Earth-Intelligence, VLEO, and Remote Sensing.
random_paper: 6
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EOI Space Domain Security
  slug: eoi-space-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eoi-space
tags:
- Satellite
- Imagery
- Earth-Intelligence
- VLEO
- Remote Sensing
- Company
website: https://eoi.space/
---
