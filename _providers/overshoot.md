---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: Pricing, prepaid balance, and checkout.
  name: Overshoot Billing API
  slug: overshoot-billing-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: The Healthz API from Overshoot — 1 operation(s) for healthz.
  name: Overshoot Healthz API
  slug: overshoot-healthz-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: The Metrics API from Overshoot — 1 operation(s) for metrics.
  name: Overshoot Metrics API
  slug: overshoot-metrics-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from Overshoot — 2 operation(s) for models.
  name: Overshoot Models API
  slug: overshoot-models-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: The Readyz API from Overshoot — 1 operation(s) for readyz.
  name: Overshoot Readyz API
  slug: overshoot-readyz-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: Create, inspect, keep alive, and delete live video streams.
  name: Overshoot Streams API
  slug: overshoot-streams-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: The V1beta API from Overshoot — 1 operation(s) for v1beta.
  name: Overshoot V1beta API
  slug: overshoot-v1beta-api
- baseURL: https://api.overshoot.ai/v1beta
  baseurl_source: declared
  description: The Chat Completions API from Overshoot — 1 operation(s) for chat completions.
  name: Overshoot Chat Completions API
  slug: overshoot-chat-completions-api
artifact_total: 21
collections:
- collection_type: open
  name: Inference Service Billing API
  slug: open-overshoot-billing-api
- collection_type: open
  name: Inference Service Billing Chat API
  slug: open-overshoot-chat-api
- collection_type: open
  name: Inference Service Billing Healthz API
  slug: open-overshoot-healthz-api
- collection_type: open
  name: Inference Service Billing Metrics API
  slug: open-overshoot-metrics-api
- collection_type: open
  name: Inference Service Billing Models API
  slug: open-overshoot-models-api
- collection_type: open
  name: Inference Service Billing Readyz API
  slug: open-overshoot-readyz-api
- collection_type: open
  name: Inference Service Billing Streams API
  slug: open-overshoot-streams-api
- collection_type: open
  name: Inference Service Billing V1beta API
  slug: open-overshoot-v1beta-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.overshoot.ai/
- group: other
  href: https://artifacts.apis.io/overshoot/capabilities/overshoot-capability-edges.yml
  title: Overshoot Business Capability Map
  type: CapabilityMap
  url: capabilities/overshoot-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/overshoot/security/overshoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overshoot-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.overshoot.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.overshoot.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.overshoot.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.overshoot.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://overshoot.ai/blogs
- group: operate
  title: ''
  type: Support
  url: https://overshoot.ai/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Overshoot-ai
- group: start
  title: ''
  type: SignUp
  url: https://platform.overshoot.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.overshoot.ai/privacy.html
- group: agent
  href: https://artifacts.apis.io/overshoot/llms/overshoot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overshoot-llms.txt
- group: auth
  href: https://artifacts.apis.io/overshoot/authentication/overshoot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overshoot-authentication.yml
- group: design
  href: https://artifacts.apis.io/overshoot/errors/overshoot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overshoot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overshoot/lifecycle/overshoot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overshoot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/overshoot/conventions/overshoot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overshoot-conventions.yml
- group: design
  href: https://artifacts.apis.io/overshoot/conformance/overshoot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overshoot-conformance.yml
- group: design
  href: https://artifacts.apis.io/overshoot/data-model/overshoot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overshoot-data-model.yml
- group: agent
  href: https://artifacts.apis.io/overshoot/mcp/overshoot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/overshoot-mcp.yml
- group: other
  href: https://artifacts.apis.io/overshoot/overlays/overshoot-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/overshoot-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/overshoot/packages/overshoot-packages.yml
  title: ''
  type: Packages
  url: packages/overshoot-packages.yml
- group: build
  href: https://artifacts.apis.io/overshoot/packages/overshoot-packages.yml
  title: ''
  type: SDKs
  url: packages/overshoot-packages.yml
- group: operate
  href: https://artifacts.apis.io/overshoot/rate-limits/overshoot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overshoot-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/overshoot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/overshoot/privacy/overshoot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/overshoot-privacy-policy.yml
created: '2026-07-17'
description: Overshoot is a real-time video understanding API. Developers create a live video stream, publish frames over WebRTC (LiveKit), then query what the camera sees with vision-language models through an OpenAI-compatible chat completions endpoint — sub-200ms inference against a large catalog of VLMs. Overshoot (YC W2026) targets physical security, safety, gaming, robotics, and consumer products, exposing stream lifecycle management, model listing, prepaid-credit billing, and per-model pricing over a single REST host at api.overshoot.ai.
image: https://platform.overshoot.ai/favicon.png
layout: provider
modified: '2026-07-20'
name: Overshoot
nav: Providers
network: true
overview: 'Overshoot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Billing API, Healthz API, Metrics API, and 5 more. Tagged areas include Company, Artificial Intelligence, Computer Vision, Video, and Video Understanding.


  The Overshoot catalog on APIs.io includes 1 Spectral governance ruleset.


  Overshoot''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 19 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Overshoot Rate Limits
  slug: overshoot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Overshoot API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: overshoot-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 17.9
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.23
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 52.1
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 38.2
  provenance:
    conformance: derived
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 75.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/overshoot/overshoot-2026-08-07T191138.png
security:
- kind: authentication
  name: Overshoot Authentication
  slug: overshoot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Overshoot Domain Security
  slug: overshoot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: overshoot-live-video-qa
  slug: overshoot-live-video-qa
  url: https://artifacts.apis.io/overshoot/skills/overshoot-live-video-qa.md
slug: overshoot
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Video
- Video Understanding
- Vision Language Models
- Real-Time
- Streaming
- WebRTC
- Inference
- Multi-Modal
- Machine Learning
website: https://www.overshoot.ai/
---
