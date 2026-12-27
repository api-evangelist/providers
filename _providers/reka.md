---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Reka Agentic Access
  operation_count: 13
  slug: reka-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Generate and manage video clips.
  name: Reka Clips API
  slug: reka-clips-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: List and describe available Reka models.
  name: Reka Models API
  slug: reka-models-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Question-answer interactions over video content.
  name: Reka QA API
  slug: reka-qa-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Research chat completions with web search.
  name: Reka Research API
  slug: reka-research-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Search across uploaded video content.
  name: Reka Search API
  slug: reka-search-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Speech transcription and translation.
  name: Reka Speech API
  slug: reka-speech-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Organize videos into named groups.
  name: Reka VideoGroups API
  slug: reka-videogroups-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Upload and manage videos for the Reka Vision platform.
  name: Reka Videos API
  slug: reka-videos-api
- baseURL: https://api.reka.ai/v1
  baseurl_source: declared
  description: Chat completions with the Reka model family.
  name: Reka Chat Completions API
  slug: reka-chat-completions-api
artifact_total: 28
collections:
- collection_type: open
  name: Reka Chat API
  slug: open-reka-chat-api
- collection_type: open
  name: Reka Chat Clips API
  slug: open-reka-clips-api
- collection_type: open
  name: Reka Chat Models API
  slug: open-reka-models-api
- collection_type: open
  name: Reka Chat QA API
  slug: open-reka-qa-api
- collection_type: open
  name: Reka Chat Research API
  slug: open-reka-research-api
- collection_type: open
  name: Reka Chat Search API
  slug: open-reka-search-api
- collection_type: open
  name: Reka Chat Speech API
  slug: open-reka-speech-api
- collection_type: open
  name: Reka Chat VideoGroups API
  slug: open-reka-videogroups-api
- collection_type: open
  name: Reka Chat Videos API
  slug: open-reka-videos-api
- collection_type: open
  name: Reka API
  slug: open-reka
common:
- group: other
  href: https://artifacts.apis.io/reka/capabilities/reka-capability-edges.yml
  title: Reka Business Capability Map
  type: CapabilityMap
  url: capabilities/reka-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/reka/plans/reka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reka-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reka/rate-limits/reka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reka-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reka/finops/reka-finops.yml
  title: ''
  type: FinOps
  url: finops/reka-finops.yml
- group: agent
  href: https://artifacts.apis.io/reka/agentic-access/reka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reka-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reka/security/reka-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reka-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reka/security/reka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reka/authentication/reka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reka-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://reka.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reka.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.reka.ai
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.reka.ai/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reka-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/RekaAI
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/rekaai
- group: company
  title: ''
  type: Blog
  url: https://reka.ai/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reka-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RekaAILabs
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.reka.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/reka/compliance/reka-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reka-compliance.yml
created: '2026-05-23'
description: Reka is a multimodal foundation model company building natively multimodal large language models capable of joint reasoning over text, image, video, and audio. The Reka model family spans Spark (1B) for embedded use cases, Edge (7B), Flash (21B), and Core (67B) for complex enterprise tasks. Reka exposes its hosted models through the Reka API at api.reka.ai with OpenAI-compatible chat completions, and also ships products including the Reka Vision Platform for enterprise perception, Reka Speech for audio understanding, and Reka Clip for creators. The platform supports flexible deployment across cloud, VPC, on-premises, and fully air-gapped environments, and the company maintains an active open-source presence on Hugging Face and GitHub including the Reka VibeEval benchmark.
finops:
- has_sources: false
  method: generated
  name: Reka Finops
  primary_unit: ''
  service_category: API
  slug: reka-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reka.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.reka.ai over HTTP.
  name: Reka MCP Server
  slug: reka
modified: '2026-05-23'
name: Reka
nav: Providers
network: true
overview: 'Reka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Clips API, Models API, QA API, and 6 more. Tagged areas include Artificial Intelligence, Multi-Modal, LLM, Speech, and Foundation Models.


  The Reka catalog on APIs.io includes 1 Spectral governance ruleset.


  Reka''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Reka Plans Pricing
  plan_count: 1
  slug: reka-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Reka Rate Limits
  slug: reka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Reka API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: reka-rules
score:
  band: thin
  composite: 32.7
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
    base: 34.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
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
screenshot: https://apis.io/screenshots/reka/reka-2026-06-20T192942.png
security:
- kind: authentication
  name: Reka Authentication
  slug: reka-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reka Domain Security
  slug: reka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reka Trust Center
  slug: reka-trust-center
  summary_line: SOC 2
slug: reka
tags:
- Artificial Intelligence
- Multi-Modal
- LLM
- Speech
- Foundation Models
- OpenAI-Compatible
- SDK
- Enterprise
- On-Premises
- Computer Vision
website: https://reka.ai
---
