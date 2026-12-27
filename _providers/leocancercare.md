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
  href: https://artifacts.apis.io/leocancercare/well-known/leocancercare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leocancercare-well-known.yml
- group: other
  href: https://artifacts.apis.io/leocancercare/hosts/leocancercare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leocancercare-hosts.yml
- group: auth
  href: https://artifacts.apis.io/leocancercare/security/leocancercare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leocancercare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leocancercare.com
coverage:
  checked: '2026-12-05'
  detail: The public website provides no developer portal or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://leocancercare.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Leo Cancer Care Ltd. develops upright radiation therapy solutions, enabling patients to receive cancer treatment while seated or standing. Their technology aims to improve comfort, reduce treatment time, and minimize exposure to healthy tissue. The company offers a range of products including particle therapy systems, photon therapy platforms, and simulation tools, serving hospitals and cancer centers worldwide. Their mission is to make radiotherapy more human and accessible through innovative upright positioning systems.
layout: provider
modified: '2026-12-05'
name: Leocancercare
nav: Providers
network: true
overview: Leocancercare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Radiation Oncology, Medical Devices, and Oncology.
random_paper: 31
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
  coverage:
    artifact_dirs: 8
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
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leocancercare/leocancercare-2026-12-08T224415.png
security:
- kind: domain-security
  name: Leocancercare Domain Security
  slug: leocancercare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leocancercare
tags:
- Company
- Healthcare
- Radiation Oncology
- Medical Devices
- Oncology
- Technology
website: https://leocancercare.com
---
