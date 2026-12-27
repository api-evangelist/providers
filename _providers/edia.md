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
- group: company
  title: ''
  type: Blog
  url: https://edia.app/blog/
- group: auth
  href: https://artifacts.apis.io/edia/security/edia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edia.app
created: '2026-07-17'
description: Edia is an AI platform for K-12 school districts focused on improving student outcomes. Its products span AI math tutoring (reported 8-23% score improvements), attendance intervention to reduce chronic absenteeism (up to 30% reduction), and District Intelligence analytics that consolidate data from student information systems (SIS), learning management systems (LMS), behavior, and wellness sources into a single view for educators and administrators. Edia reports serving 200+ districts and 500K+ students. The company is backed by Felicis and was added to the API Evangelist network as a portfolio-sourced company profile. Edia does not currently publish a public developer portal, API reference, or API specification, so this profile carries only verifiable company identity and probed domain-security posture.
image: https://edia.app/linkpreview.jpg
layout: provider
modified: '2026-10-06'
name: Edia
nav: Providers
network: true
overview: 'Edia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Artificial Intelligence.


  Edia''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.14
      facet: regulatory
      mean: 18.4
      score: 4.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edia/edia-2026-07-25T212841.png
security:
- kind: domain-security
  name: Edia Domain Security
  slug: edia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edia
tags:
- Company
- Education
- EdTech
- K-12
- Artificial Intelligence
- Tutoring
- Attendance
- Analytics
- Student Outcomes
website: https://edia.app
---
