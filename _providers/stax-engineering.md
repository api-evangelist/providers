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
  href: https://artifacts.apis.io/stax-engineering/hosts/stax-engineering-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stax-engineering-hosts.yml
- group: other
  href: https://artifacts.apis.io/stax-engineering/vendors/stax-engineering-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stax-engineering-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.staxengineering.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/stax-engineering/security/stax-engineering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stax-engineering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.staxengineering.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.staxengineering.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Stax Engineering delivers emissions capture and control technologies that bridge the gap between current industrial processes and a clean‑air future. The company provides systems for maritime, data‑center, and on‑site emissions reduction, partnering with customers to design, install, and operate solutions that meet regulatory standards and sustainability goals. Founded to address climate challenges, Stax Engineering combines engineering expertise with innovative carbon‑capture hardware to enable measurable reductions in greenhouse‑gas emissions across multiple industries.
image: https://www.staxengineering.com/wp-content/uploads/2024/08/Toyota-Logo-N-1.svg
layout: provider
modified: '2026-12-18'
name: STAX Engineering
nav: Providers
network: true
overview: STAX Engineering is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Emissions, Capture, Control, clean‑air, and Technology.
random_paper: 16
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STAX Engineering Domain Security
  slug: stax-engineering-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stax-engineering
tags:
- Emissions
- Capture
- Control
- clean‑air
- Technology
- Industries
website: https://www.staxengineering.com
---
