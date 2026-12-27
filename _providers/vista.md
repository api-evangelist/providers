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
- group: company
  title: ''
  type: Website
  url: https://vista.ai/
- group: company
  title: ''
  type: Blog
  url: https://vista.ai/news/
- group: operate
  title: ''
  type: Support
  url: https://vista.ai/contact-us/
- group: auth
  href: https://artifacts.apis.io/vista/security/vista-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vista-domain-security.yml
created: '2026-07-17'
description: Vista AI is a Redwood City, California medical technology company building AI-powered software that automates cardiac and general MRI acquisition. Its FDA-cleared Vista AI Scan product lets technologists of varying skill levels perform high-quality, standardized MRI exams across multiple hospital sites without on-site specialists, claiming faster scan times, more available scan slots, and reduced imaging backlogs. Surfaced as a portfolio company of Khosla Ventures. As of this enrichment pass the company publishes a product/marketing website only — there is no public API, developer portal, documentation, OpenAPI, SDK, or developer surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vista.png
layout: provider
modified: '2026-07-21'
name: Vista
nav: Providers
network: true
overview: 'Vista is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, MRI, and Artificial Intelligence.


  Vista''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 31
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
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 55.4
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
screenshot: https://apis.io/screenshots/vista/vista-2026-09-02T170045.png
security:
- kind: domain-security
  name: Vista Domain Security
  slug: vista-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vista
tags:
- Company
- Healthcare
- Medical Imaging
- MRI
- Artificial Intelligence
- Cardiac Imaging
- Medical Devices
website: https://vista.ai/
---
