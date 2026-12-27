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
  url: https://videa.ai/platform/insights
- group: auth
  href: https://artifacts.apis.io/videa-health/security/videa-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videa-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.videa.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/videaai
- group: other
  title: ''
  type: Resources
  url: https://videa.ai/resources
- group: other
  title: ''
  type: Platform
  url: https://www.videa.ai/platform
- group: company
  title: ''
  type: News
  url: https://www.videa.ai/news
created: '2026-07-05'
description: VideaHealth (VideaAI) is an FDA-cleared dental artificial intelligence platform that analyzes dental radiographs to detect clinical findings such as caries, bone loss, calculus, and periapical lesions, and to surface aligner and implant treatment opportunities. VideaAI runs as ambient, chairside AI embedded directly inside dental practice-management and imaging systems (Dentrix, Denticon, Open Dental, Eaglesoft, Carestream, Dexis, Apteryx XVWeb, and others) - as soon as an X-ray is captured, the platform analyzes it and returns findings in the tools clinicians already use. Its detection, findings, study, and integration capabilities are delivered through partner-gated, embedded integrations rather than a public, self-serve developer API; there is no publicly documented REST API, developer portal, SDK, or OpenAPI definition as of this writing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/videa-health.png
layout: provider
modified: '2026-10-06'
name: VideaHealth
nav: Providers
network: true
overview: 'VideaHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Healthcare, Artificial Intelligence, Medical Imaging, and Radiograph Analysis.


  VideaHealth''s developer surface includes engineering blog, product news, and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.02
  coverage:
    artifact_dirs: 6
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/videa-health/videa-health-2026-09-02T165851.png
security:
- kind: domain-security
  name: VideaHealth Domain Security
  slug: videa-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: videa-health
tags:
- Dental
- Healthcare
- Artificial Intelligence
- Medical Imaging
- Radiograph Analysis
- Diagnostics
- Computer Vision
- FDA Cleared
- Gated API
website: https://www.videa.ai
---
