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
- description: Surgery Intelligence platform delivering structured playbooks for operating rooms.
  name: eXeX
  slug: exex
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://exex.ai/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exex.ai/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://exex.ai/team
- group: auth
  href: https://artifacts.apis.io/exex/security/exex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exex-trust-center.yml
- group: other
  href: https://artifacts.apis.io/exex/hosts/exex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exex-hosts.yml
- group: other
  href: https://artifacts.apis.io/exex/vendors/exex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exex-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exex/security/exex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exex.ai
coverage:
  checked: '2026-12-01'
  detail: The provider's website https://exex.ai contains no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://exex.ai
  - status: 200
    url: https://exex.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: eXeX provides a Surgery Intelligence platform that captures best‑practice knowledge from leading surgeons and delivers structured playbooks to every operating‑room team member. The solution optimizes OR experience, reduces latency, and improves safety by ensuring consistent, real‑time guidance across devices, from back‑office systems to sterile‑field displays. It aims to replace fragmented tribal knowledge with a unified, data‑driven operating system for surgical teams.
image: https://exex.ai/assets/hero-1600.jpg
layout: provider
modified: '2026-12-01'
name: eXeX
nav: Providers
network: true
overview: eXeX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surgery, Intelligence, Healthcare, and Platform.
random_paper: 2
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 12.1
      score: 8.5
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eXeX Domain Security
  slug: exex-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: eXeX Trust Center
  slug: exex-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: exex
tags:
- Company
- Surgery
- Intelligence
- Healthcare
- Platform
website: https://exex.ai
---
