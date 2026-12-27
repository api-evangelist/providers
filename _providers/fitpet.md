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
- description: Fitpet Korean site providing pet services
  name: fitpet
  slug: fitpet
artifact_total: 2
common:
- group: other
  title: ''
  type: Leadership
  url: https://fitpet.co.kr/team
- group: other
  href: https://artifacts.apis.io/fitpet/hosts/fitpet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fitpet-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fitpet/security/fitpet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitpet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitpet.co.kr
coverage:
  checked: '2026-12-18'
  detail: Home page returns a JavaScript shell with no machine-readable API spec
  evidence:
  - status: 200
    url: https://fitpet.co.kr
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Fitpet provides a platform that connects pet owners with veterinary services, pet care products, and community resources. The company aims to simplify pet health management by offering scheduling tools, telemedicine consultations, and a marketplace for pet supplies. Fitpet’s services are designed to improve the wellbeing of pets through integrated digital solutions, fostering better communication between owners, veterinarians, and service providers.
layout: provider
modified: '2026-12-02'
name: Fitpet
nav: Providers
network: true
overview: Fitpet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, Veterinary, Telehealth, and Marketplace.
random_paper: 12
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fitpet Domain Security
  slug: fitpet-domain-security
  summary_line: TLSv1.2 · DMARC
slug: fitpet
tags:
- Company
- Pets
- Veterinary
- Telehealth
- Marketplace
website: https://fitpet.co.kr
---
