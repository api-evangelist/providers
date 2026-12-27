---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Speechmatics Agentic Access
  operation_count: 15
  slug: speechmatics-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 2
apis:
- description: WebSocket API for low-latency real-time streaming transcription supporting live audio input, speaker diarization, and partial/final transcript events.
  name: Speechmatics Realtime Transcription API
  slug: realtime-transcription-api
- description: REST API for programmatic management of projects, API keys, usage tracking, and account administration.
  name: Speechmatics Management API
  slug: management-api
- description: REST API for converting text to natural-sounding speech with multiple voice options and language support.
  name: Speechmatics Text-to-Speech API
  slug: text-to-speech-api
- baseURL: https://mp.speechmatics.com/v1
  baseurl_source: contract
  description: The API Keys API from Speechmatics — 2 operation(s) for api keys.
  name: Speechmatics API Keys API
  slug: speechmatics-api-keys-api
- baseURL: https://asr.api.speechmatics.com/v2
  baseurl_source: declared
  description: The Jobs API from Speechmatics — 4 operation(s) for jobs.
  name: Speechmatics Jobs API
  slug: speechmatics-jobs-api
- baseURL: https://mp.speechmatics.com/v1
  baseurl_source: contract
  description: The Projects API from Speechmatics — 2 operation(s) for projects.
  name: Speechmatics Projects API
  slug: speechmatics-projects-api
- baseURL: https://asr.api.speechmatics.com/v2
  baseurl_source: declared
  description: The Usage API from Speechmatics — 1 operation(s) for usage.
  name: Speechmatics Usage API
  slug: speechmatics-usage-api
artifact_total: 23
collections:
- collection_type: open
  name: Speechmatics Batch Transcription API Keys API
  slug: open-speechmatics-api-keys-api
- collection_type: open
  name: Speechmatics Batch Transcription API Keys Jobs API
  slug: open-speechmatics-jobs-api
- collection_type: open
  name: Speechmatics Batch Transcription API Keys Projects API
  slug: open-speechmatics-projects-api
- collection_type: open
  name: Speechmatics Batch Transcription API Keys Usage API
  slug: open-speechmatics-usage-api
common:
- group: other
  href: https://artifacts.apis.io/speechmatics/capabilities/speechmatics-capability-edges.yml
  title: Speechmatics Business Capability Map
  type: CapabilityMap
  url: capabilities/speechmatics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/speechmatics/agentic-access/speechmatics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/speechmatics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/speechmatics/security/speechmatics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/speechmatics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/speechmatics/security/speechmatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speechmatics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/speechmatics/authentication/speechmatics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speechmatics-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.speechmatics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.speechmatics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/speechmatics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/speechmatics
- group: other
  title: ''
  type: X
  url: https://x.com/Speechmatics
- group: company
  title: ''
  type: Blog
  url: https://www.speechmatics.com/company/articles-and-news/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.speechmatics.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.speechmatics.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.speechmatics.com/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/speechmatics
- group: commercial
  href: https://artifacts.apis.io/speechmatics/plans/speechmatics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speechmatics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/speechmatics/rate-limits/speechmatics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/speechmatics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/speechmatics/finops/speechmatics-finops.yml
  title: ''
  type: FinOps
  url: finops/speechmatics-finops.yml
- group: other
  href: https://artifacts.apis.io/speechmatics/compliance/speechmatics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/speechmatics-compliance.yml
created: 2026-06-12
description: Speechmatics is an enterprise-grade speech intelligence platform headquartered in Cambridge, UK, offering highly accurate speech-to-text APIs supporting 55+ languages with batch and real-time transcription modes. The platform provides REST APIs for batch transcription job management and WebSocket APIs for low-latency real-time streaming transcription, along with speaker diarization, speaker identification, custom vocabulary, sentiment analysis, translation, and topic detection. Speechmatics also offers a Text-to-Speech API, a Voice Agent API (early access), and a Management API for programmatic account and API key management. Deployments are available as cloud SaaS, containerized on-premises, Kubernetes, and virtual appliance options.
examples:
- key_count: 7
  name: Speechmatics Batch Transcription Job
  slug: speechmatics-batch-transcription-job
finops:
- has_sources: true
  method: derived
  name: Speechmatics Finops
  primary_unit: hour
  service_category: ''
  slug: speechmatics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/speechmatics.png
json_schemas:
- name: JobConfig
  property_count: 14
  slug: speechmatics-job-config
jsonld:
- class_count: 13
  name: Speechmatics Context
  property_count: 18
  slug: speechmatics-context
layout: provider
modified: '2026-06-12'
name: Speechmatics
nav: Providers
network: true
overview: 'Speechmatics publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Keys API, Jobs API, Projects API, and 4 more. Tagged areas include Speech Recognition, Speech-to-Text, Transcription, Real-Time Transcription, and Batch Transcription.


  The Speechmatics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Speechmatics'' developer surface includes authentication, documentation, engineering blog, pricing, developer portal, and 14 more developer resources.'
plans:
- name: Speechmatics Plans Pricing
  plan_count: 13
  slug: speechmatics-plans-pricing
- name: Speechmatics Price Estimates
  plan_count: 0
  slug: speechmatics-price-estimates
random_paper: 33
rate_limits:
- limit_count: 11
  name: Speechmatics Rate Limits
  slug: speechmatics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Speechmatics — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: speechmatics-jsonschema-spectral-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 17.9
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.3
    catalog_earned_first_party: 12.0
    catalog_gap: 45.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 9.8
    contract_quality: 65.6
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/speechmatics/speechmatics-2026-06-20T194303.png
security:
- kind: authentication
  name: Speechmatics Authentication
  slug: speechmatics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Speechmatics Domain Security
  slug: speechmatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Speechmatics Trust Center
  slug: speechmatics-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: speechmatics
tags:
- Speech Recognition
- Speech-to-Text
- Transcription
- Real-Time Transcription
- Batch Transcription
- Speaker Diarization
- Text-to-Speech
- Voice AI
- Natural Language Processing
- Audio Processing
- WebSocket
- REST
- Voice
website: https://www.speechmatics.com/
---
