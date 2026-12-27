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
- group: agent
  href: https://artifacts.apis.io/monterismedical/llms/monterismedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monterismedical-llms.txt
- group: other
  title: ''
  type: Leadership
  url: https://www.monteris.com/about-monteris/leadership/
- group: other
  href: https://artifacts.apis.io/monterismedical/hosts/monterismedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monterismedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/monterismedical/vendors/monterismedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monterismedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monterismedical/security/monterismedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monterismedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monteris.com
coverage:
  checked: '2026-12-22'
  detail: api.monteris.com returned no response for attempted OpenAPI spec URLs.
  evidence:
  - status: no-response
    url: https://api.monteris.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Monteris, a Zimmer Biomet company, delivers minimally invasive laser ablation technology for brain oncology and drug‑resistant epilepsy. The firm provides a comprehensive platform that integrates clinical data, device performance monitoring, and regulatory compliance tools for healthcare professionals. Through its NeuroBlate® system and related services, Monteris supports physicians in treatment planning, patient monitoring, and outcomes research, aiming to improve patient care and advance minimally invasive therapeutic options.
image: https://i0.wp.com/www.monteris.com/wp-content/uploads/2025/11/NeuroBlate-home-banner.jpg?fit=1920%2C1080&ssl=1
layout: provider
modified: '2026-12-16'
name: Monteris
nav: Providers
network: true
overview: Monteris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Laser Ablation, and Neurotechnology.
random_paper: 0
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance:
    mcp: derived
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
  name: Monteris Domain Security
  slug: monterismedical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: monterismedical
tags:
- Company
- Healthcare
- Medical Devices
- Laser Ablation
- Neurotechnology
website: https://www.monteris.com
---
