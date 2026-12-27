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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified Operations Platform (统一运维平台) for developers
  name: Medlinker Developer Portal
  slug: medlinker-developer-portal
- description: Documentation portal for Medlinker services
  name: Medlinker Documentation
  slug: medlinker-documentation
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/medlinker/hosts/medlinker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medlinker-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.medlinker.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://dev.medlinker.com/
- group: auth
  href: https://artifacts.apis.io/medlinker/security/medlinker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medlinker-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/medlinker/security/medlinker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medlinker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medlinker.com/index
coverage:
  checked: '2026-12-16'
  detail: Developer portal at https://dev.medlinker.com/ serves a JavaScript‑rendered UI with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.medlinker.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Medlinker, operating under 北京智医方程科技有限公司, provides an AI-driven medical platform that integrates clinical decision support, patient data management, and AI-powered diagnostic assistance. Their MedGPT engine helps clinicians navigate complex cases by presenting evidence-based pathways, while the Medex application offers patients direct access to personalized health insights. The company focuses on creating a continuous, patient‑centered AI ecosystem that connects doctors, patients, and insurers through a unified platform.
layout: provider
modified: '2026-12-15'
name: Medlinker
nav: Providers
network: true
overview: 'Medlinker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Medical, and Platform.


  Medlinker''s developer surface includes documentation and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Medlinker Domain Security
  slug: medlinker-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Medlinker Vulnerability Disclosure
  slug: medlinker-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: medlinker
tags:
- Company
- Artificial Intelligence
- Healthcare
- Medical
- Platform
website: https://www.medlinker.com/index
---
