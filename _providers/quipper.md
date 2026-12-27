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
  href: https://artifacts.apis.io/quipper/security/quipper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quipper-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/quipper/llms/quipper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quipper-llms.txt
- group: company
  title: ''
  type: Website
  url: https://quipper.com
created: '2026-07-17'
description: Quipper is an online learning platform founded in 2010 that describes itself as a "Distributor of Wisdom," building web and mobile e-learning products that let students and teachers study and manage coursework regardless of geographic or economic circumstances. The company operates regional education services across Japan, Indonesia, and the Philippines, pairing digital lesson content and assessments with tools for schools and teachers. Quipper is a 500 Global portfolio company. As of this enrichment pass no public developer portal, API documentation, or machine-readable API surface was found on its public web properties; this profile captures its verified web and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quipper.png
layout: provider
modified: '2026-07-20'
name: Quipper
nav: Providers
network: true
overview: Quipper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, EdTech, and Students.
random_paper: 14
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quipper/quipper-2026-09-02T152704.png
security:
- kind: domain-security
  name: Quipper Domain Security
  slug: quipper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quipper
tags:
- Company
- Education
- E-Learning
- EdTech
- Students
- Teachers
website: https://quipper.com
---
