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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Colossyan Agentic Access
  operation_count: 10
  slug: colossyan-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.colossyan.com/api/v1
  baseurl_source: declared
  description: List avatars/presenters and create custom Instant avatars.
  name: Colossyan Avatars API
  slug: colossyan-avatars-api
- baseURL: https://app.colossyan.com/api/v1
  baseurl_source: declared
  description: Non-versioned, experimental endpoints subject to change.
  name: Colossyan Experimental API
  slug: colossyan-experimental-api
- baseURL: https://app.colossyan.com/api/v1
  baseurl_source: declared
  description: Retrieve and delete completed videos.
  name: Colossyan Generated Videos API
  slug: colossyan-generated-videos-api
- baseURL: https://app.colossyan.com/api/v1
  baseurl_source: declared
  description: Create and manage asynchronous video-generation jobs.
  name: Colossyan Video Generation API
  slug: colossyan-video-generation-api
- baseURL: https://app.colossyan.com/api/v1
  baseurl_source: declared
  description: List available AI voices.
  name: Colossyan Voices API
  slug: colossyan-voices-api
artifact_total: 19
collections:
- collection_type: open
  name: Colossyan Avatars API
  slug: open-colossyan-avatars-api
- collection_type: open
  name: Colossyan Avatars Experimental API
  slug: open-colossyan-experimental-api
- collection_type: open
  name: Colossyan Avatars Generated Videos API
  slug: open-colossyan-generated-videos-api
- collection_type: open
  name: Colossyan Avatars Video Generation API
  slug: open-colossyan-video-generation-api
- collection_type: open
  name: Colossyan Avatars Voices API
  slug: open-colossyan-voices-api
- collection_type: open
  name: Colossyan API
  slug: open-colossyan
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.colossyan.com/pricing/
- group: agent
  href: https://artifacts.apis.io/colossyan/agentic-access/colossyan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/colossyan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/colossyan/security/colossyan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/colossyan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/colossyan/security/colossyan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colossyan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/colossyan/authentication/colossyan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/colossyan-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/colossyan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/colossyan
- group: company
  title: ''
  type: Website
  url: https://www.colossyan.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.colossyan.com
- group: commercial
  href: https://artifacts.apis.io/colossyan/plans/colossyan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/colossyan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/colossyan/rate-limits/colossyan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/colossyan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/colossyan/finops/colossyan-finops.yml
  title: ''
  type: FinOps
  url: finops/colossyan-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.colossyan.com/blog
created: '2026-06-21'
description: Colossyan is an AI avatar and video generation platform for learning and development. Its REST API turns scripts into studio-quality videos with AI avatars and voices, lists avatars/presenters, voices and templates, supports instant avatar and voice clone creation, and exposes asynchronous video-generation jobs with webhook callbacks. API access requires a Business or Enterprise plan.
finops:
- has_sources: true
  method: generated
  name: Colossyan Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: colossyan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/colossyan.png
layout: provider
modified: '2026-06-21'
name: Colossyan
nav: Providers
network: true
overview: 'Colossyan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Avatars API, Experimental API, Generated Videos API, and 2 more. Tagged areas include Artificial Intelligence, Video Generation, Avatars, and Learning and Development.


  The Colossyan catalog on APIs.io includes 1 Spectral governance ruleset.


  Colossyan''s developer surface includes pricing, authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Colossyan Plans Pricing
  plan_count: 5
  slug: colossyan-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Colossyan Rate Limits
  slug: colossyan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Colossyan API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: colossyan-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 17.9
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 31.4
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/colossyan/colossyan-2026-07-25T210058.png
security:
- kind: authentication
  name: Colossyan Authentication
  slug: colossyan-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Colossyan Domain Security
  slug: colossyan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Colossyan Trust Center
  slug: colossyan-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: colossyan
tags:
- Artificial Intelligence
- Video Generation
- Avatars
- Learning and Development
website: https://www.colossyan.com
---
