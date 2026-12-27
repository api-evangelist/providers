---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/tesseractinvestment-com/hosts/tesseractinvestment-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tesseractinvestment-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tesseractinvestment-com/security/tesseractinvestment-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesseractinvestment-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tesseractinvestment.com/
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were discoverable despite probing known hosts.
  evidence:
  - status: host-unresolved
    url: https://api.tesseractinvestment.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: 'Tesseract is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by sapphire-ventures) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 40
  name: Tesseractinvestment Com Context
  property_count: 37
  slug: tesseractinvestment-com-context
layout: provider
modified: '2026-10-29'
name: Tesseract
nav: Providers
network: true
overview: 'Tesseract is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Tesseract catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: Tesseract Plans Pricing
  plan_count: 0
  slug: tesseractinvestment-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Tesseract Rate Limits
  slug: tesseractinvestment-com-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
  coverage:
    artifact_dirs: 27
    catalog_earned: 26.0
    catalog_earned_first_party: 0.0
    catalog_gap: 89.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 26.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tesseract Authentication
  slug: tesseractinvestment-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Tesseract Domain Security
  slug: tesseractinvestment-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tesseractinvestment-com
tags:
- Company
website: https://tesseractinvestment.com/
---
