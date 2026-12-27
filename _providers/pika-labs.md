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
    agent_skills: verified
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
    pagination_ratio: na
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pika Labs Agentic Access
  operation_count: 5
  slug: pika-labs-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Pika's video generation models are exposed through the fal.ai inference platform. Use fal.ai's standard REST submission + polling API to access Pika models.
  name: Pika via fal.ai
  slug: fal
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: Cancel an in-flight request.
  name: Pika Labs Cancel API
  slug: pika-labs-cancel-api
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: Retrieve the result of a completed request.
  name: Pika Labs Result API
  slug: pika-labs-result-api
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: Inspect request status.
  name: Pika Labs Status API
  slug: pika-labs-status-api
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: Submit inference requests.
  name: Pika Labs Submission API
  slug: pika-labs-submission-api
artifact_total: 18
collections:
- collection_type: open
  name: Pika Labs via fal.ai Queue Cancel API
  slug: open-pika-labs-cancel-api
- collection_type: open
  name: Pika Labs via fal.ai Queue Cancel Result API
  slug: open-pika-labs-result-api
- collection_type: open
  name: Pika Labs via fal.ai Queue Cancel Status API
  slug: open-pika-labs-status-api
- collection_type: open
  name: Pika Labs via fal.ai Queue Cancel Submission API
  slug: open-pika-labs-submission-api
- collection_type: open
  name: Pika Labs via fal.ai Queue API
  slug: open-pika-labs
common:
- group: company
  title: ''
  type: Blog
  url: https://pika.art/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pika.art/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/pika_labs
- group: design
  href: https://artifacts.apis.io/pika-labs/vocabulary/pika-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pika-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pika-labs/json-ld/pika-labs-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/pika-labs-context.jsonld
- group: agent
  href: https://artifacts.apis.io/pika-labs/agentic-access/pika-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pika-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pika-labs/security/pika-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pika-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pika-labs/authentication/pika-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pika-labs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pika-Labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pika-labs
- group: company
  title: ''
  type: Website
  url: https://pika.art/
- group: docs
  title: ''
  type: Documentation
  url: https://fal.ai/models?keywords=pika
- group: commercial
  href: https://artifacts.apis.io/pika-labs/plans/pika-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pika-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pika-labs/rate-limits/pika-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pika-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pika-labs/finops/pika-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/pika-labs-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pika-labs/Pika-Skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pika-labs/Pika-Plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pika-labs/pika-create-plugin
created: '2026-05-08'
description: Pika Labs is an AI video generation platform offering text-to-video, image-to-video, and video editing capabilities. As of May 2026 Pika does not publish a first-party REST API on its main domain; production API access is provided through partner aggregators (notably fal.ai) which host hosted endpoints for Pika models.
finops:
- has_sources: true
  method: generated
  name: Pika Labs Finops
  primary_unit: ''
  service_category: AI
  slug: pika-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pika-labs.png
jsonld:
- class_count: 5
  name: Pika Labs Context
  property_count: 23
  slug: pika-labs-context
layout: provider
modified: '2026-05-08'
name: Pika Labs
nav: Providers
network: true
overview: 'Pika Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cancel API, Result API, Status API, and 2 more. Tagged areas include Artificial Intelligence, Video Generation, Multi-Modal, and Generative.


  The Pika Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pika Labs'' developer surface includes engineering blog, pricing, authentication, documentation, and 14 more developer resources.'
plans:
- name: Pika Labs Plans Pricing
  plan_count: 2
  slug: pika-labs-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Pika Labs Rate Limits
  slug: pika-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Pika Labs API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: pika-labs-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 17.9
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 62.5
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 31.4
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pika-labs/pika-labs-2026-06-20T191707.png
security:
- kind: authentication
  name: Pika Labs Authentication
  slug: pika-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pika Labs Domain Security
  slug: pika-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pika-labs
tags:
- Artificial Intelligence
- Video Generation
- Multi-Modal
- Generative
website: https://pika.art/
---
