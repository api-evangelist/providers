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
  href: https://artifacts.apis.io/zitara/hosts/zitara-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zitara-hosts.yml
- group: other
  href: https://artifacts.apis.io/zitara/vendors/zitara-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zitara-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zitara.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/zitara/security/zitara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zitara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zitara.com
coverage:
  checked: '2026-12-25'
  detail: No public API documentation or machine-readable contract was found on the company's website.
  evidence:
  - status: 200
    url: https://www.zitara.com
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Zitara provides on‑premise software algorithms—Zitara Power, Zitara Balance, and Zitara Insight—that monitor cell‑level data in battery energy storage systems to deliver real‑time power, energy, and balance signals, as well as historical performance analysis. The solutions are aimed at utilities, independent power producers, and operators seeking to improve asset availability, unlock additional capacity, and reduce downtime without relying on external network connections.
image: https://cdn.prod.website-files.com/638fa87f6484d77de39a3a89/640cac21760bf34bf6770e43_zitara-logo-opengraph.png
layout: provider
modified: '2026-12-25'
name: Zitara
nav: Providers
network: true
overview: Zitara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Battery Management, Energy Storage, Utilities, Asset Optimization, and On‑premise Software.
random_paper: 11
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 13.2
      score: 6.9
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zitara Domain Security
  slug: zitara-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zitara
tags:
- Battery Management
- Energy Storage
- Utilities
- Asset Optimization
- On‑premise Software
website: https://www.zitara.com
---
