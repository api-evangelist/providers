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
  href: https://artifacts.apis.io/bounce-imaging/hosts/bounce-imaging-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bounce-imaging-hosts.yml
- group: other
  href: https://artifacts.apis.io/bounce-imaging/vendors/bounce-imaging-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bounce-imaging-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bounceimaging.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bounceimaging.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://bounceimaging.com/news/
- group: auth
  href: https://artifacts.apis.io/bounce-imaging/security/bounce-imaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bounce-imaging-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bounceimaging.com/
- group: other
  href: https://artifacts.apis.io/bounce-imaging/privacy/bounce-imaging-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bounce-imaging-privacy-policy.yml
coverage:
  checked: '2026-10-03'
  detail: No developer portal or API documentation is publicly available.
  evidence:
  - status: 404
    url: https://bounceimaging.com/developer
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Bounce Imaging provides advanced imaging solutions for law enforcement, public safety, and defense sectors. Their product line includes rugged thermal cameras, K‑9 mounted systems, and remote sensing platforms designed for tactical operations, rescue missions, and border security. The company emphasizes real‑time video analytics, durability in harsh environments, and integration with command‑and‑control systems.
layout: provider
modified: '2026-10-03'
name: Bounce Imaging
nav: Providers
network: true
overview: Bounce Imaging is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Imaging, Law Enforcement, Defense, and Public Safety.
random_paper: 13
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 19.0
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bounce-imaging/bounce-imaging-2026-11-03T122348.png
security:
- kind: domain-security
  name: Bounce Imaging Domain Security
  slug: bounce-imaging-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bounce-imaging
tags:
- Company
- Imaging
- Law Enforcement
- Defense
- Public Safety
website: https://bounceimaging.com/
---
