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
  title: Google
  type: ParentCompany
  url: https://apis.io/providers/google/
- group: auth
  href: https://artifacts.apis.io/socratic/security/socratic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socratic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.socratic.com
created: '2026-07-17'
description: Socratic is an AI-powered homework help and learning app that lets students photograph or type a question and receive curated explanations, videos, and step-by-step resources across math, science, literature, and social studies. Founded in 2013 and backed at the early stage by investors including Andreessen Horowitz, Socratic was acquired by Google in 2018 and now operates as "Socratic by Google," a free consumer mobile app whose homework-help capabilities have largely been folded into Google Lens. Socratic publishes no public API, developer portal, SDKs, or documented developer surface; this profile records it as an acquired consumer product with no independent API footprint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/socratic.png
layout: provider
modified: '2026-07-21'
name: Socratic
nav: Providers
network: true
overview: Socratic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Learning, and Artificial Intelligence.
random_paper: 16
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.06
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
  previous_composite: 2.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/socratic/socratic-2026-09-02T160041.png
security:
- kind: domain-security
  name: Socratic Domain Security
  slug: socratic-domain-security
  summary_line: TLSv1.3
slug: socratic
tags:
- Company
- Education
- EdTech
- Learning
- Artificial Intelligence
- Homework Help
- Consumer App
- Mobile
website: https://www.socratic.com
---
