---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VideoUpscaler Agentic Access
  operation_count: 5
  slug: videoupscaler-co-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://videoupscaler.co/api/v1
  baseurl_source: declared
  description: The Account API from VideoUpscaler — 1 operation(s) for account.
  name: VideoUpscaler Account API
  slug: videoupscaler-co-account-api
- baseURL: https://videoupscaler.co/api/v1
  baseurl_source: declared
  description: The Tasks API from VideoUpscaler — 2 operation(s) for tasks.
  name: VideoUpscaler Tasks API
  slug: videoupscaler-co-tasks-api
- baseURL: https://videoupscaler.co/api/v1
  baseurl_source: declared
  description: The Uploads API from VideoUpscaler — 1 operation(s) for uploads.
  name: VideoUpscaler Uploads API
  slug: videoupscaler-co-uploads-api
- baseURL: https://videoupscaler.co/api/v1
  baseurl_source: declared
  description: The Upscale API from VideoUpscaler — 1 operation(s) for upscale.
  name: VideoUpscaler Upscale API
  slug: videoupscaler-co-upscale-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/videoupscaler-co/capabilities/videoupscaler-co-capability-edges.yml
  title: VideoUpscaler Business Capability Map
  type: CapabilityMap
  url: capabilities/videoupscaler-co-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/vocabulary/videoupscaler-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/videoupscaler-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/data-model/videoupscaler-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/videoupscaler-co-data-model.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videoupscaler.co/terms-of-service
- group: agent
  href: https://artifacts.apis.io/videoupscaler-co/agentic-access/videoupscaler-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/videoupscaler-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/videoupscaler-co/rate-limits/videoupscaler-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/videoupscaler-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/videoupscaler-co/plans/videoupscaler-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videoupscaler-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/rules/videoupscaler-co-rules.yml
  title: ''
  type: Spectral
  url: rules/videoupscaler-co-rules.yml
- group: agent
  href: https://artifacts.apis.io/videoupscaler-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/conventions/videoupscaler-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/videoupscaler-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/conventions/videoupscaler-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/videoupscaler-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/videoupscaler-co/authentication/videoupscaler-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/videoupscaler-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/errors/videoupscaler-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/videoupscaler-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/videoupscaler-co/conformance/videoupscaler-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/videoupscaler-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/videoupscaler-co/llms/videoupscaler-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videoupscaler-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/videoupscaler-co/mcp/videoupscaler-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/videoupscaler-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/videoupscaler-co/well-known/videoupscaler-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/videoupscaler-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/videoupscaler-co/hosts/videoupscaler-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videoupscaler-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/videoupscaler-co/vendors/videoupscaler-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videoupscaler-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/videoupscaler-co/packages/videoupscaler-co-packages.yml
  title: ''
  type: SDKs
  url: packages/videoupscaler-co-packages.yml
- group: build
  href: https://artifacts.apis.io/videoupscaler-co/packages/videoupscaler-co-packages.yml
  title: ''
  type: Packages
  url: packages/videoupscaler-co-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videoupscaler.co/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://videoupscaler.co/blog
- group: auth
  href: https://artifacts.apis.io/videoupscaler-co/security/videoupscaler-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videoupscaler-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videoupscaler.co/
- group: docs
  title: ''
  type: Documentation
  url: https://videoupscaler.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://videoupscaler.co/pricing
created: '2026-11-28'
description: VideoUpscaler provides an AI-powered video enhancement platform that upscales blurry clips to sharp 1080p, 2K or 4K resolution online. Users can try the service with free credits without installing any software, making high‑quality video upscaling accessible and fast.
image: https://videoupscaler.co/og-image.png
json_schemas:
- name: Account
  property_count: 0
  slug: videoupscaler-co-account
- name: CreateUploadRequest
  property_count: 0
  slug: videoupscaler-co-create-upload-request
- name: CreateUpscaleRequest
  property_count: 0
  slug: videoupscaler-co-create-upscale-request
- name: TaskList
  property_count: 0
  slug: videoupscaler-co-task-list
- name: Task
  property_count: 0
  slug: videoupscaler-co-task
- name: UploadTarget
  property_count: 0
  slug: videoupscaler-co-upload-target
layout: provider
mcp_servers:
- description: Remote MCP server at videoupscaler.co requiring an API key.
  name: VideoUpscaler MCP Server
  slug: videoupscaler-co-mcp-yml
modified: '2026-11-28'
name: VideoUpscaler
nav: Providers
network: true
overview: 'VideoUpscaler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Tasks API, Uploads API, and 1 more. Tagged areas include Artificial Intelligence, Video, Upscaling, Online, and Media.


  The VideoUpscaler catalog on APIs.io includes 1 Spectral governance ruleset.


  VideoUpscaler''s developer surface includes authentication, engineering blog, documentation, pricing, and 23 more developer resources.'
plans:
- name: VideoUpscaler Plans Pricing
  plan_count: 3
  slug: videoupscaler-co-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: VideoUpscaler Rate Limits
  slug: videoupscaler-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: VideoUpscaler API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: videoupscaler-co-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 20.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VideoUpscaler Authentication
  slug: videoupscaler-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VideoUpscaler Domain Security
  slug: videoupscaler-co-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: videoupscaler-co-upscale-video
  slug: videoupscaler-co-upscale-video
  url: https://artifacts.apis.io/videoupscaler-co/skills/videoupscaler-co-upscale-video.md
slug: videoupscaler-co
tags:
- Artificial Intelligence
- Video
- Upscaling
- Online
- Media
website: https://videoupscaler.co/
---
