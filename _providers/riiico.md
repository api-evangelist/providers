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
- group: auth
  href: https://artifacts.apis.io/riiico/security/riiico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riiico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riiico.com
- group: start
  title: ''
  type: Login
  url: https://app.riiico.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riiico.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/riiico/
- group: other
  href: https://artifacts.apis.io/riiico/privacy/riiico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riiico-privacy-policy.yml
created: '2026-07-17'
description: RIIICO is a Duesseldorf-based industrial software company building 3D-AI tools that digitalize the factory shop floor. Its platform turns reality scans (point clouds) of existing plants into CAD-ready, pre-classified 3D models, cutting 3D modeling time by up to 80% and accelerating factory retrofit, robot programming, and simulation. RIIICO integrates with NVIDIA Omniverse (OpenUSD) and Siemens Xcelerator, and counts Siemens, Volvo, and Schaeffler among its customers. It won the Siemens Inventors of the Year Award 2024 and is backed by Earlybird, PiLabs, and seed + speed. No public API, SDK, or developer documentation surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riiico.png
layout: provider
modified: '2026-07-21'
name: Riiico
nav: Providers
network: true
overview: Riiico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Digital Twin, 3D, and Factory Automation.
random_paper: 39
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/riiico/riiico-2026-09-02T153822.png
security:
- kind: domain-security
  name: Riiico Domain Security
  slug: riiico-domain-security
  summary_line: TLSv1.3 · DMARC
slug: riiico
tags:
- Company
- Manufacturing
- Digital Twin
- 3D
- Factory Automation
- Industrial
- Artificial Intelligence
- Simulation
website: https://riiico.com
---
