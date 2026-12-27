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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: KeyGarden API providing stamping and QR push services
  name: KeyGarden API
  slug: keygarden-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/keygarden-io/security/keygarden-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keygarden-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keygarden.io/
created: '2026-12-25'
description: KeyGarden provides a proof‑of‑record service that stamps digital files with a cryptographic fingerprint, offering both standard and QR‑code based C.P. Push transfers. Enterprises can use the platform to verify that documents, invoices, certificates, and shipment records remain unchanged, with free verification and metered pricing. The service includes prepaid packs, per‑stamp billing, and optional supreme timestamps anchored to RFC 3161 and Bitcoin. It targets supply‑chain participants, logistics providers, energy readouts, and public procurement agencies, offering API‑driven integration for automated stamping and verification.
layout: provider
modified: '2026-12-25'
name: KeyGarden
nav: Providers
network: true
overview: KeyGarden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 15
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.14
  coverage:
    artifact_dirs: 3
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KeyGarden Domain Security
  slug: keygarden-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keygarden-io
tags:
- Company
website: https://keygarden.io/
---
