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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/eos-ai/security/eos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloeos.ai/
- group: start
  title: ''
  type: Login
  url: https://my.helloeos.ai/login
- group: start
  title: ''
  type: Demo
  url: https://calendly.com/arya-helloeos/30min
created: '2026-07-17'
description: 'Eos AI is a San Francisco healthcare technology company building an autonomous operating system for healthcare that helps clinics and hospitals identify eligible patients and enable early care interventions. The platform connects to fragmented clinical systems (EHRs, imaging archives, labs, scheduling, and billing), resolves patient identities across sites and encounters, and links records into a continuous longitudinal history that can be searched and analyzed as one distributed database. Two harmonization products anchor the stack: VERA standardizes medical imaging across scanners, sites, and protocols to improve model performance and shorten deployment, and LUCIA structures EHR free text, ICD, SNOMED, and clinical signals into a unified representation for downstream analytics. On top of the harmonized data, Eos runs predictive models over full patient trajectories and drives automations into hospital workflows, reporting roughly 3x administrative productivity and 37% revenue
  recovery in early deployments. Founded in 2025 by Arya Khokhar and backed by Y Combinator (Winter 2026 batch). Its application is gated at my.helloeos.ai; no public developer API, OpenAPI, or developer portal has been published to date, so this profile captures the company identity and the security posture of its public web surface.'
image: https://www.helloeos.ai/static/images/favicon.png
layout: provider
modified: '2026-07-19'
name: Eos AI
nav: Providers
network: true
overview: Eos AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Artificial Intelligence, and Machine Learning.
random_paper: 14
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eos-ai/eos-ai-2026-07-25T213503.png
security:
- kind: domain-security
  name: Eos AI Domain Security
  slug: eos-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eos-ai
tags:
- Company
- Health
- Healthcare
- Artificial Intelligence
- Machine Learning
- Clinical Data
- Data Harmonization
- Medical Imaging
- Predictive Analytics
- Hospital Operations
website: https://www.helloeos.ai/
---
