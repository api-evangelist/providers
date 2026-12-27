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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/micsi/well-known/micsi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/micsi-well-known.yml
- group: other
  href: https://artifacts.apis.io/micsi/hosts/micsi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/micsi-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.micsi.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.micsi.com/privacy/
- group: auth
  href: https://artifacts.apis.io/micsi/security/micsi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micsi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.micsi.co/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.micsi.co/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: MICSI (Microstructure Imaging Inc.) develops software that upgrades existing MRI and PET scanners into higher‑throughput, higher‑value clinical assets. Its FDA‑cleared MICSI‑RMT suite enhances diffusion and functional MRI image quality, while MICSI‑PET enhances PET image quality. The company targets medical imaging providers seeking to improve image resolution, reduce scan time, and extend the life of older scanner hardware.
image: https://www.micsi.com/app/uploads/Open-Graph-Image-FDA-Cleared.png
layout: provider
modified: '2026-12-21'
name: MICSI
nav: Providers
network: true
overview: 'MICSI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Imaging Software, MRI Enhancement, PET Enhancement, Radiology, and Medical Imaging.


  MICSI''s developer surface includes support and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.04
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MICSI Domain Security
  slug: micsi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: micsi
tags:
- Imaging Software
- MRI Enhancement
- PET Enhancement
- Radiology
- Medical Imaging
website: https://www.micsi.co/
---
