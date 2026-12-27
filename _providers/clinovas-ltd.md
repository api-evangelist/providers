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
- group: company
  title: ''
  type: Blog
  url: https://clinova.ai/blog/
- group: auth
  href: https://artifacts.apis.io/clinovas-ltd/security/clinovas-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinovas-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clinova.ai
created: '2026-07-17'
description: Clinovas LTD (Clinova, clinova.ai) is an AI-powered patient recruitment platform for clinical trials. Per the company's own site, it matches eligible patients to trials in minutes rather than months using AI-powered patient matching against hospital electronic health records (EHR). The solution is hospital-based and HIPAA-compliant, targeting clinical research organizations and trial sponsors operating in emerging markets including Eastern Europe and the CIS region. Backed by 500 Global. Added to the API Evangelist network as a company profile; no public developer API, OpenAPI, or developer portal was found at the time of enrichment.
image: https://clinova.ai/cover.webp
layout: provider
modified: '2026-10-06'
name: Clinovas
nav: Providers
network: true
overview: 'Clinovas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Patient Recruitment, AI Matching, and EHR Integration.


  Clinovas'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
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
screenshot: https://apis.io/screenshots/clinovas-ltd/clinovas-ltd-2026-07-25T205631.png
security:
- kind: domain-security
  name: Clinovas Domain Security
  slug: clinovas-ltd-domain-security
  summary_line: TLSv1.3
slug: clinovas-ltd
tags:
- Company
- Clinical Trials
- Patient Recruitment
- AI Matching
- EHR Integration
- HIPAA Compliant
- Health Tech
- Clinical Research
- CRO Software
website: https://clinova.ai
---
