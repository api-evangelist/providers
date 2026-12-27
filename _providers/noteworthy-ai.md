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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/noteworthy-ai/security/noteworthy-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/noteworthy-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.noteworthy.ai/
- group: auth
  href: https://artifacts.apis.io/noteworthy-ai/security/noteworthy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noteworthy-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://noteworthy.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/44348712
- group: company
  title: ''
  type: Website
  url: https://noteworthy.ai/
- group: other
  href: https://artifacts.apis.io/noteworthy-ai/privacy/noteworthy-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noteworthy-ai-privacy-policy.yml
created: '2026-07-17'
description: Noteworthy AI is a Techstars-backed company delivering AI-powered grid inspection for electric utilities. Its Noteworthy Inspect product mounts smart cameras on utility fleet vehicles and applies computer-vision and machine-learning analytics to automatically identify pole defects, inventory grid components, and assess distribution-infrastructure conditions during routine operations, without dedicated inspection crews. Use cases span asset inventory and inspection, lighting audits, storm-damage assessment, vegetation management, and joint-use equipment tracking, helping utilities cut inspection operating costs while improving grid reliability and safety. Customers include FirstEnergy, NextEra Energy, Exelon, Xcel Energy, Alabama Power, and Georgia Power; technology partners include NVIDIA, Dell Technologies, Esri, and EPRI. Noteworthy AI is SOC 2 Type II compliant. The company publishes no public API, SDK, or developer surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noteworthy-ai.png
layout: provider
modified: '2026-07-20'
name: Noteworthy AI
nav: Providers
network: true
overview: 'Noteworthy AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Machine Learning, and Electric Utilities.


  Noteworthy AI''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.58
      facet: regulatory
      mean: 13.2
      score: 9.3
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noteworthy-ai/noteworthy-ai-2026-08-07T185545.png
security:
- kind: domain-security
  name: Noteworthy AI Domain Security
  slug: noteworthy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Noteworthy AI Trust Center
  slug: noteworthy-ai-trust-center
  summary_line: SOC 2
slug: noteworthy-ai
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Machine Learning
- Electric Utilities
- Grid Inspection
- Energy
- Infrastructure
website: https://noteworthy.ai/
---
