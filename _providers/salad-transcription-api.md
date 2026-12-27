---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL_template: http://{{api url}}
  baseurl_source: spec_template
  description: The default API from Salad Transcription API — 2 operation(s) for default.
  name: Salad Transcription API Default API
  slug: salad-transcription-api-default-api
artifact_total: 14
collections:
- collection_type: open
  name: Salad Transcription default API
  slug: open-salad-transcription-api-default-api
common:
- group: commercial
  href: https://artifacts.apis.io/salad-transcription-api/plans/salad-transcription-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salad-transcription-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salad-transcription-api/rate-limits/salad-transcription-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salad-transcription-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salad-transcription-api/finops/salad-transcription-api-finops.yml
  title: ''
  type: FinOps
  url: finops/salad-transcription-api-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.salad.com/
- group: auth
  href: https://artifacts.apis.io/salad-transcription-api/security/salad-transcription-api-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salad-transcription-api-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/salad-transcription-api/security/salad-transcription-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salad-transcription-api-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SaladTechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salad-technologies
- group: build
  title: Postman Workspace
  type: PostmanWorkspace
  url: https://www.postman.com/salad-apis/salad/overview
- group: commercial
  title: Salad GPU Cloud Pricing | Rent GPUs from $0.02/hr
  type: Pricing
  url: https://salad.com/pricing
- group: company
  title: Salad GPU Cloud Pricing | Rent GPUs from $0.02/hr
  type: About
  url: https://salad.com/pricing
- group: company
  title: Blog - SaladCloud Blog
  type: Blog
  url: https://blog.salad.com/
- group: auth
  title: Security | Salad
  type: Security
  url: https://salad.com/security
- group: commercial
  title: Privacy
  type: PrivacyPolicy
  url: https://salad.com/privacy
- group: commercial
  title: Terms | Salad
  type: TermsOfService
  url: https://salad.com/terms
- group: operate
  title: Press About Salad
  type: PressReleases
  url: https://salad.com/press
- group: auth
  title: Trust Center - Salad
  type: Trust
  url: https://trust.salad.com/
- group: other
  href: https://artifacts.apis.io/salad-transcription-api/privacy/salad-transcription-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salad-transcription-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salad-transcription-api/compliance/salad-transcription-api-compliance.yml
  title: ''
  type: Attestations
  url: compliance/salad-transcription-api-compliance.yml
created: '2024-11-17'
description: Salad Transcription API provides speech-to-text conversion powered by Salad's distributed GPU cloud network. Designed for high-volume audio and video transcription workloads with support for 97 languages, speaker diarization, and caption generation.
examples:
- key_count: 6
  name: Salad Get Transcript Example
  slug: salad-get-transcript-example
- key_count: 6
  name: Salad Transcribe Example
  slug: salad-transcribe-example
finops:
- has_sources: false
  method: generated
  name: Salad Transcription API Finops
  primary_unit: request
  service_category: API
  slug: salad-transcription-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salad-transcription-api.png
json_schemas:
- name: Salad Transcription Job
  property_count: 8
  slug: salad-transcription-job
json_structures:
- name: Salad Transcription API Structure
  property_count: 0
  slug: salad-transcription-api-structure
jsonld:
- class_count: 6
  name: Salad Transcription Api Context
  property_count: 19
  slug: salad-transcription-api-context
layout: provider
modified: '2026-05-02'
name: Salad Transcription API
nav: Providers
network: true
overview: 'Salad Transcription API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Default API. Tagged areas include Audio Transcription, Captions, Diarization, GPU, and Speech Recognition.


  The Salad Transcription API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salad Transcription API''s developer surface includes pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Salad Transcription API Plans Pricing
  plan_count: 3
  slug: salad-transcription-api-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Salad Transcription API Rate Limits
  slug: salad-transcription-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Salad Transcription API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: salad-transcription-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Salad Transcription API API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 2
  slug: salad-transcription-api-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 56.1
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 21.4
  previous_composite: 39.6
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salad-transcription-api/salad-transcription-api-2026-06-20T193339.png
security:
- kind: domain-security
  name: Salad Transcription API Domain Security
  slug: salad-transcription-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Salad Transcription API Trust Center
  slug: salad-transcription-api-trust-center
  summary_line: SOC 2
slug: salad-transcription-api
tags:
- Audio Transcription
- Captions
- Diarization
- GPU
- Speech Recognition
- Transcription
- Video Processing
website: https://www.salad.com/
---
