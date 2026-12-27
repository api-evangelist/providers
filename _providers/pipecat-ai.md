---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Pipecat Agentic Access
  operation_count: 24
  slug: pipecat-ai-agentic-access
  summary_line: 24 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Open-source (BSD 2-Clause) Python framework whose interface is the pipecat-ai library, not a REST API. Applications wire FrameProcessors into a Pipeline, where Frames carry audio, text, images, and co
  name: Pipecat Framework (Python SDK)
  slug: pipecat-framework-python-sdk
- description: Realtime media transport layer of the framework. Bidirectional audio, video, and data flow over Daily WebRTC, SmallWebRTC, LiveKit, FastAPI WebSocket server, and telephony serializers (Twilio, Telnyx,
  name: Transports (WebRTC/WebSocket)
  slug: transports-webrtc-websocket
- baseURL: https://api.pipecat.daily.co/v1
  baseurl_source: declared
  description: Create, list, update, and delete deployed agents and inspect logs and sessions.
  name: Pipecat Agents API
  slug: pipecat-ai-agents-api
- baseURL: https://api.pipecat.daily.co/v1
  baseurl_source: declared
  description: Build container images for agent deployments.
  name: Pipecat Builds API
  slug: pipecat-ai-builds-api
- baseURL: https://api.pipecat.daily.co/v1
  baseurl_source: declared
  description: Organization properties and available regions.
  name: Pipecat Organization API
  slug: pipecat-ai-organization-api
- baseURL: https://api.pipecat.daily.co/v1
  baseurl_source: declared
  description: Manage secret sets and individual secrets used by agents.
  name: Pipecat Secrets API
  slug: pipecat-ai-secrets-api
- baseURL: https://api.pipecat.daily.co/v1
  baseurl_source: declared
  description: Start, stop, and proxy requests to running agent sessions.
  name: Pipecat Sessions API
  slug: pipecat-ai-sessions-api
artifact_total: 20
collections:
- collection_type: open
  name: Pipecat Cloud Agents API
  slug: open-pipecat-ai-agents-api
- collection_type: open
  name: Pipecat Cloud Agents Builds API
  slug: open-pipecat-ai-builds-api
- collection_type: open
  name: Pipecat Cloud Agents Organization API
  slug: open-pipecat-ai-organization-api
- collection_type: open
  name: Pipecat Cloud Agents Secrets API
  slug: open-pipecat-ai-secrets-api
- collection_type: open
  name: Pipecat Cloud Agents Sessions API
  slug: open-pipecat-ai-sessions-api
- collection_type: open
  name: Pipecat Cloud API
  slug: open-pipecat-ai
common:
- group: other
  href: https://artifacts.apis.io/pipecat-ai/capabilities/pipecat-ai-capability-edges.yml
  title: Pipecat Business Capability Map
  type: CapabilityMap
  url: capabilities/pipecat-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipecat-ai/agentic-access/pipecat-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipecat-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pipecat-ai/security/pipecat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipecat-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pipecat-ai/authentication/pipecat-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipecat-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipecat-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/daily-co
- group: company
  title: ''
  type: Website
  url: https://www.pipecat.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pipecat.ai
- group: commercial
  href: https://artifacts.apis.io/pipecat-ai/plans/pipecat-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipecat-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pipecat-ai/rate-limits/pipecat-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipecat-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipecat-ai/finops/pipecat-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/pipecat-ai-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipecat-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipecat-ai/pipecat-examples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipecat-ai/gradient-bang
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipecat-ai/pipecat-context-hub
created: '2026-06-21'
description: Pipecat is an open-source Python framework (created by Daily) for building realtime voice and multimodal AI agents. It orchestrates pipelines of frames through pluggable services (STT, LLM, TTS, vision) and transports (Daily WebRTC, WebSocket, SmallWebRTC, telephony). Pipecat Cloud adds a hosted platform with a REST control API for deploying agents and starting/stopping agent sessions at scale.
finops:
- has_sources: true
  method: generated
  name: Pipecat Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: pipecat-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pipecat-ai.png
layout: provider
modified: '2026-06-21'
name: Pipecat
nav: Providers
network: true
overview: 'Pipecat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Builds API, Organization API, and 4 more. Tagged areas include Artificial Intelligence, Voice, Multi-Modal, Agents, and Real-Time.


  The Pipecat catalog on APIs.io includes 1 Spectral governance ruleset.


  Pipecat''s developer surface includes authentication, documentation, and 13 more developer resources.'
plans:
- name: Pipecat Plans Pricing
  plan_count: 3
  slug: pipecat-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Pipecat Rate Limits
  slug: pipecat-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Pipecat API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: pipecat-ai-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 17.9
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.2
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.2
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
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pipecat-ai/pipecat-ai-2026-09-02T151314.png
security:
- kind: authentication
  name: Pipecat Authentication
  slug: pipecat-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pipecat Domain Security
  slug: pipecat-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pipecat-ai
tags:
- Artificial Intelligence
- Voice
- Multi-Modal
- Agents
- Real-Time
- Framework
website: https://www.pipecat.ai
---
