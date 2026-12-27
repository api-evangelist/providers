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
- description: KIMSHEALTH provides healthcare services and may expose APIs, but no machine‑readable contract was found.
  name: KIMSHEALTH API
  slug: kimshealth-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kimshealth/hosts/kimshealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kimshealth-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kimshealth.org/blog
- group: auth
  href: https://artifacts.apis.io/kimshealth/security/kimshealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kimshealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kimshealth.org
created: '2026-12-14'
description: KIMSHEALTH is a multispeciality and super‑speciality hospital network operating in Kerala and Tamil Nadu, India. It provides a wide range of medical services including cardiology, neurology, oncology, organ transplantation, and outpatient care across several locations such as Trivandrum, Kollam, Kottayam, Perintalmanna and Nagercoil. The organization focuses on advanced diagnostics, patient‑centred treatment, and community health initiatives, aiming to deliver high‑quality healthcare to diverse populations.
image: https://web-admin.kimshealth.org/uploads/Outlook_Awards_KIMSHEALTH_2025_3db19523a8_3bdab20590.webp
layout: provider
modified: '2026-12-14'
name: KIMSHEALTH
nav: Providers
network: true
overview: 'KIMSHEALTH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitals, Multispecialty, Healthcare, Cardiology, and Orthopedics.


  KIMSHEALTH''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KIMSHEALTH Domain Security
  slug: kimshealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kimshealth
tags:
- Hospitals
- Multispecialty
- Healthcare
- Cardiology
- Orthopedics
- Oncology
- Emergency Medicine
website: https://kimshealth.org
---
