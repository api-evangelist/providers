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
- description: API reference for Koerber Pharma (PAS‑X MES) not publicly documented
  name: Koerber Pharma API
  slug: koerber-pharma-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/koerber-pharma/well-known/koerber-pharma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koerber-pharma-security.txt
- group: agent
  href: https://artifacts.apis.io/koerber-pharma/well-known/koerber-pharma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koerber-pharma-well-known.yml
- group: other
  href: https://artifacts.apis.io/koerber-pharma/hosts/koerber-pharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koerber-pharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/koerber-pharma/vendors/koerber-pharma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koerber-pharma-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.koerber.com/de/ueber-uns/leadership
- group: auth
  href: https://artifacts.apis.io/koerber-pharma/security/koerber-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koerber-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.koerber.com/
coverage:
  checked: '2026-11-09'
  detail: Main site renders JavaScript shell; no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://koerber-pharma.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Körber Pharma, part of the Körber Group, provides the PAS‑X MES solution for pharmaceutical manufacturing. The company offers integrated manufacturing execution systems that enable pharma companies to manage production, ensure compliance, and improve efficiency across the drug development lifecycle. Körber Pharma leverages digital technologies to support regulated environments, offering tools for batch management, quality control, and data integrity, aligning with industry standards and regulatory requirements.
image: https://www.koerber.com/_next/image?url=https%3A%2F%2Fbrandassets.koerber.com%2Fm%2F5cd83002ee737879%2Fwebimage-Koerber-logo-social-media-pages.jpg&w=1800&q=75
layout: provider
modified: '2026-11-09'
name: Körber Pharma (PAS-X MES)
nav: Providers
network: true
overview: Körber Pharma (PAS-X MES) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharma, MES, Manufacturing, and Digital.
random_paper: 24
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 12.1
      score: 8.1
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koerber-pharma/koerber-pharma-2026-12-08T223230.png
security:
- kind: domain-security
  name: Körber Pharma (PAS-X MES) Domain Security
  slug: koerber-pharma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koerber-pharma
tags:
- Company
- Pharma
- MES
- Manufacturing
- Digital
website: https://www.koerber.com/
---
