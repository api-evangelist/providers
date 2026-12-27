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
  href: https://artifacts.apis.io/catena-biosciences/hosts/catena-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catena-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/catena-biosciences/vendors/catena-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catena-biosciences-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catenabio.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catenabio.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/catena-biosciences/security/catena-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catena-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.catenabiosciences.com/
coverage:
  checked: '2026-12-14'
  detail: Catena Biosciences provides biotech services and does not expose a public API.
  evidence:
  - status: 0
    url: https://api.catenabio.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: CatenaBio develops the CysTyr™ Conjugation Platform that creates Multi-Payload Conjugates (MPCs) for antibody‑drug conjugate (ADC) therapeutics. The platform enables attachment of multiple payloads of any size to a single antibody with precise site control and improved stability. CatenaBio focuses on solid‑tumor indications with high unmet need, aiming to deliver dual‑payload ADCs that show preclinical superiority to current standards of care.
layout: provider
modified: '2026-12-13'
name: Catena Biosciences
nav: Providers
network: true
overview: Catena Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Development, Oncology, and Multi-Payload Conjugates.
random_paper: 24
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Catena Biosciences Domain Security
  slug: catena-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: catena-biosciences
tags:
- Company
- Biotechnology
- Drug Development
- Oncology
- Multi-Payload Conjugates
- Therapeutics
website: https://www.catenabiosciences.com/
---
