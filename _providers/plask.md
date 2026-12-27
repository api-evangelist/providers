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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Plask Agentic Access
  operation_count: 25
  slug: plask-agentic-access
  summary_line: 25 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Health API from Plask, for health.
  name: Plask Health API
  slug: plask-health-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Internal API from Plask, for internal.
  name: Plask Internal API
  slug: plask-internal-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Jobs API from Plask, for jobs.
  name: Plask Jobs API
  slug: plask-jobs-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Keys API from Plask, for keys.
  name: Plask Keys API
  slug: plask-keys-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Me API from Plask, for me.
  name: Plask Me API
  slug: plask-me-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Realtime API from Plask, for realtime.
  name: Plask Realtime API
  slug: plask-realtime-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Uploads API from Plask, for uploads.
  name: Plask Uploads API
  slug: plask-uploads-api
- baseURL: https://pose-api.plask.ai
  baseurl_source: declared
  description: The Usage API from Plask, for usage.
  name: Plask Usage API
  slug: plask-usage-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/plask/agentic-access/plask-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plask-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plask/plans/plask-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plask-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plask/rules/plask-rules.yml
  title: ''
  type: Spectral
  url: rules/plask-rules.yml
- group: design
  href: https://artifacts.apis.io/plask/json-ld/plask-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plask-context.jsonld
- group: design
  href: https://artifacts.apis.io/plask/vocabulary/plask-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plask-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plask/data-model/plask-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plask-data-model.yml
- group: design
  href: https://artifacts.apis.io/plask/conventions/plask-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plask-conventions.yml
- group: design
  href: https://artifacts.apis.io/plask/conventions/plask-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plask-conventions.yml
- group: auth
  href: https://artifacts.apis.io/plask/security/plask-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plask-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/plask/errors/plask-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plask-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plask/conformance/plask-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plask-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plask/llms/plask-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plask-llms.txt
- group: other
  href: https://artifacts.apis.io/plask/hosts/plask-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plask-hosts.yml
- group: other
  href: https://artifacts.apis.io/plask/vendors/plask-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plask-vendors.yml
- group: start
  title: ''
  type: Login
  url: http://motion.plask.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://motion.plask.ai/dashboard/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://plask.ai/en-US/docs/52
- group: docs
  title: ''
  type: APIReference
  url: https://pose-api.plask.ai/docs
- group: auth
  href: https://artifacts.apis.io/plask/security/plask-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plask-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plask/security/plask-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plask-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plask.ai
- group: docs
  title: ''
  type: Documentation
  url: https://plask.ai/en-US/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://plask.ai/en-US/pricing
- group: company
  title: ''
  type: Blog
  url: https://plask.ai/en-US/blog
created: '2026-12-19'
description: Plask provides AI-powered motion capture technology that turns video footage into 3D character animation. Users can upload videos, extract precise motion data, and apply it to 3D models in formats like FBX, BVH, GLB, FBX, VRM, and PMX. The platform supports physics simulation, auto‑blinking, and integrates with Blender and Unreal Engine, offering free trials and various pricing plans for creators, studios, and developers.
image: https://plask.ai/api/og?tenant=plask&path=&locale=en
json_schemas:
- name: Completion
  property_count: 4
  slug: plask-completion
- name: Failure
  property_count: 3
  slug: plask-failure
- name: JobRequest
  property_count: 5
  slug: plask-job-request
- name: KeyRequest
  property_count: 2
  slug: plask-key-request
- name: Progress
  property_count: 6
  slug: plask-progress
- name: SessionRequest
  property_count: 7
  slug: plask-session-request
jsonld:
- class_count: 10
  name: Plask Context
  property_count: 29
  slug: plask-context
layout: provider
modified: '2026-12-19'
name: Plask
nav: Providers
network: true
overview: 'Plask publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Health API, Internal API, Jobs API, and 5 more. Tagged areas include Company, Artificial Intelligence, Motion Capture, 3DAnimation, and Video Processing.


  The Plask catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plask''s developer surface includes getting-started guide, API reference, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Plask Plans Pricing
  plan_count: 3
  slug: plask-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Plask API Rules
  rule_count: 35
  severity_counts:
    error: 27
    hint: 0
    info: 2
    warn: 6
  slug: plask-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 38.2
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Plask Domain Security
  slug: plask-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plask Vulnerability Disclosure
  slug: plask-vulnerability-disclosure
  summary_line: no policy recorded
slug: plask
tags:
- Company
- Artificial Intelligence
- Motion Capture
- 3DAnimation
- Video Processing
website: https://plask.ai
---
