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
  href: https://artifacts.apis.io/marso-robotics/hosts/marso-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marso-robotics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/marso-robotics/security/marso-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marso-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marsorobotics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marsorobotics.com/candidate-privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Marso Robotics' public site is a 4-page marketing and careers presence (home, careers, candidate privacy policy in English and French) with no developers, API, docs or SDK section; the company sells autonomous warehouse robots and publishes no machine-readable contract, no API host and no developer portal.
  evidence:
  - status: 200
    url: https://marsorobotics.com/sitemap.xml
  - status: 404
    url: https://marsorobotics.com/api
  - status: 404
    url: https://marsorobotics.com/docs
  - status: 404
    url: https://marsorobotics.com/developers
  - status: 404
    url: https://marsorobotics.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Marso Robotics is a France-based robotics company (SAS, RCS Lille Métropole 988 990 578, headquartered at 12 allée de la Houlette, 59910 Bondues) building an autonomous robotics platform for warehouse logistics. Its brownfield-ready robots are designed to drop into existing warehouses with no infrastructure changes, taking on repetitive high-strain logistics tasks – picking, sorting, palletizing, depalletizing, container unloading, packing and decanting – alongside the operator's field teams rather than replacing their workflows. The company is backed by Partech.
image: https://marsorobotics.com/api/og?id=homePage&type=homePage
layout: provider
modified: '2026-12-24'
name: Marso Robotics
nav: Providers
network: true
overview: Marso Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Logistics, and Autonomous Systems.
random_paper: 20
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marso Robotics Domain Security
  slug: marso-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marso-robotics
tags:
- Company
- Robotics
- Warehouse Automation
- Logistics
- Autonomous Systems
- Supply Chain
- Hardware
- France
website: https://marsorobotics.com/
---
