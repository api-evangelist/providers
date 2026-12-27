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
  href: https://artifacts.apis.io/ai-vivo/security/ai-vivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-vivo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivivo.co/
- group: operate
  title: ''
  type: Contact
  url: https://aivivo.co/contactus/
created: '2026-07-17'
description: AI VIVO (AIVIVO LTD) is a Cambridge, England based drug-discovery company that combines systems pharmacology with artificial intelligence to accelerate the identification and de-risking of therapeutic candidates. Its "Organome" platform simulates biological processes at the target, cell, organ, and organism levels and ranks drug candidates by their phenotypic effects at the tissue level, without relying on prior knowledge of the disease or compounds. The approach gained recognition in 2020 when the platform ranked roughly 90,000 compounds for COVID-19 and surfaced dexamethasone as a top candidate weeks before its clinical benefit was widely reported. AI VIVO is backed by DCVC and other life-science and applied-AI investors. As of this profile the company publishes a minimal public web presence (a home and contact page) and exposes no public developer API, documentation, or SDK.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ai-vivo.png
layout: provider
modified: '2026-07-17'
name: Ai Vivo
nav: Providers
network: true
overview: Ai Vivo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug Discovery, Systems Pharmacology, and Biotechnology.
random_paper: 19
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 5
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
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/ai-vivo/ai-vivo-2026-07-25T195345.png
security:
- kind: domain-security
  name: Ai Vivo Domain Security
  slug: ai-vivo-domain-security
  summary_line: TLSv1.3
slug: ai-vivo
tags:
- Company
- Artificial Intelligence
- Drug Discovery
- Systems Pharmacology
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Machine Learning
- Healthcare
website: https://aivivo.co/
---
