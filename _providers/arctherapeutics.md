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
  href: https://artifacts.apis.io/arctherapeutics/hosts/arctherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arctherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/arctherapeutics/security/arctherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arctherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arctherapeutics.com
coverage:
  checked: 2026-09-25
  detail: Main site returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.arctherapeutics.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Arctherapeutics develops and provides specialized radiosurgical solutions for the treatment of brain metastases. The company partners with hospitals to deliver turnkey systems, including the Zap X radiosurgical unit, and offers comprehensive support ranging from facility design to virtual tumor boards. Their mission focuses on innovative management of metastatic brain tumors, integrating multidisciplinary clinical, technical, and operational expertise to improve patient outcomes.
layout: provider
modified: '2026-09-25'
name: Arctherapeutics
nav: Providers
network: true
overview: Arctherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Radiosurgery, and Oncology.
random_paper: 7
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Arctherapeutics Domain Security
  slug: arctherapeutics-domain-security
  summary_line: TLSv1.3
slug: arctherapeutics
tags:
- Company
- Healthcare
- Medical Devices
- Radiosurgery
- Oncology
website: https://www.arctherapeutics.com
---
