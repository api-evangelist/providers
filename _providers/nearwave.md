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
  href: https://artifacts.apis.io/nearwave/well-known/nearwave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nearwave-well-known.yml
- group: other
  href: https://artifacts.apis.io/nearwave/hosts/nearwave-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nearwave-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nearwave.co/privacy-policy-2/
- group: company
  title: ''
  type: Newsroom
  url: https://nearwave.co/company/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NearWave
- group: auth
  href: https://artifacts.apis.io/nearwave/security/nearwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nearwave.co
coverage:
  checked: '2026-12-23'
  detail: NearWave provides hardware spectroscopy products and does not expose a software API.
  evidence:
  - status: 200
    url: https://nearwave.co
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: NearWave develops advanced near‑infrared spectroscopy technology for safe, non‑invasive tissue imaging. Their frequency‑domain NIRS (fdNIRS) platform measures optical absorption and scattering in deep tissue (1‑2.5 cm), enabling quantitative biomarkers such as regional oxygen saturation and hemoglobin concentrations. This supports clinicians in building predictive diagnostic models and offers a modern alternative to invasive monitoring. NearWave’s solutions target research, clinical trials, and point‑of‑care settings, emphasizing high‑resolution metabolic insight without radiation.
layout: provider
modified: '2026-12-23'
name: NearWave
nav: Providers
network: true
overview: NearWave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include fdNIRS, tissue imaging, biomedical optics, research device, and Clinical Research.
random_paper: 17
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 12.1
      score: 8.4
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NearWave Domain Security
  slug: nearwave-domain-security
  summary_line: TLSv1.3
slug: nearwave
tags:
- fdNIRS
- tissue imaging
- biomedical optics
- research device
- Clinical Research
- Health Assessment
website: https://nearwave.co
---
