---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.relievant.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.intracept.com/home.html — a different registrable domain (relievant.com -> intracept.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Boston Scientific
  type: ParentCompany
  url: https://apis.io/providers/boston-scientific/
- group: auth
  href: https://artifacts.apis.io/relievant-medsystems/security/relievant-medsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relievant-medsystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.relievant.com
- group: company
  title: Intracept Procedure
  type: Website
  url: https://www.intracept.com
created: '2026-07-17'
description: Relievant Medsystems is a medical device company that developed the Intracept Procedure, a minimally invasive treatment that uses radiofrequency ablation of the basivertebral nerve to relieve chronic vertebrogenic low back pain. Originally venture-backed (including by Canaan Partners), Relievant was acquired by Boston Scientific in 2023, and the Intracept system is now marketed under the Boston Scientific portfolio. The company is a clinical medical-device business focused on physicians, hospitals, and patients rather than a software or API platform, and it publishes no public developer API, SDK, or technical integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relievant-medsystems.png
layout: provider
modified: '2026-07-21'
name: Relievant Medsystems
nav: Providers
network: true
overview: Relievant Medsystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Pain Management.
random_paper: 37
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/relievant-medsystems/relievant-medsystems-2026-09-02T153317.png
security:
- kind: domain-security
  name: Relievant Medsystems Domain Security
  slug: relievant-medsystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relievant-medsystems
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Pain Management
- Spine
- Neuromodulation
website: https://www.relievant.com
---
