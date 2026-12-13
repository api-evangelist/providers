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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Luma AI Agentic Access
  operation_count: 13
  slug: luma-labs-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Credits API from Luma AI — 1 operation(s) for credits.
  name: Luma AI Credits API
  slug: luma-labs-credits-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Generations API from Luma AI — 4 operation(s) for generations.
  name: Luma AI Generations API
  slug: luma-labs-generations-api
- description: Agent-style image generation/editing with a reasoning endpoint and a generation endpoint. Uses /v1/generations submit and /v1/generations/{generation_id} polling pattern at https://agents.lumalabs.ai/
  name: Luma Agents API (uni-1)
  slug: agents-uni
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Ping API from Luma AI, for ping.
  name: Luma AI Ping API
  slug: luma-labs-ping-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Concepts API from Luma AI, for concepts.
  name: Luma AI Concepts API
  slug: luma-labs-concepts-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Image API from Luma AI, for image.
  name: Luma AI Image API
  slug: luma-labs-image-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The System API from Luma AI, for system.
  name: Luma AI System API
  slug: luma-labs-system-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Video API from Luma AI, for video.
  name: Luma AI Video API
  slug: luma-labs-video-api
artifact_total: 34
collections:
- collection_type: open
  name: Luma Dream Machine Concepts API
  slug: open-luma-labs-concepts-api
- collection_type: open
  name: Luma Dream Machine Concepts Credits API
  slug: open-luma-labs-credits-api
- collection_type: open
  name: Luma Dream Machine Concepts Generations API
  slug: open-luma-labs-generations-api
- collection_type: open
  name: Luma Dream Machine Concepts Image API
  slug: open-luma-labs-image-api
- collection_type: open
  name: Luma Dream Machine Concepts System API
  slug: open-luma-labs-system-api
- collection_type: open
  name: Luma Dream Machine Concepts Video API
  slug: open-luma-labs-video-api
- collection_type: open
  name: Luma Dream Machine API
  slug: open-luma-labs
common:
- group: agent
  href: https://artifacts.apis.io/luma-labs/mcp/luma-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luma-labs-mcp.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/rules/luma-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/luma-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/json-ld/luma-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/luma-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/luma-labs/vocabulary/luma-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/luma-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/luma-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/data-model/luma-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/luma-labs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/luma-labs/changelog/luma-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/luma-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/conventions/luma-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/luma-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/conventions/luma-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luma-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/errors/luma-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/luma-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/luma-labs/conformance/luma-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luma-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/luma-labs/llms/luma-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luma-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/luma-labs/well-known/luma-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luma-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/luma-labs/hosts/luma-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luma-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/luma-labs/integrations/luma-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/luma-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/luma-labs/vendors/luma-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luma-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/luma-labs/packages/luma-labs-packages.yml
  title: ''
  type: Packages
  url: packages/luma-labs-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://auth.lumalabs.ai/sign-up?client_id=client_01JEPBX392F635E24E17DGY3NX&redirect_uri=https%3A%2F%2Fapp.lumalabs.ai%2Fauth%2Fcallback&state=Fe26.2*1*a8f47162be7c349964bd26aa86fe890bfbdd30cc893cb8ba31ef49bbcd52ed93*l_TR1YUpadXKBothfXA9Cw*CU34jfGX_1UJSAQRaIGFzoL1eKT0LtNep_zwU3c6vA1Ofmb6TZCsWCVRljWtUozxXgTYDiee-wurzMBR2O_koyiHZuJo5JJ-N20fctW0qZLLmFrVbiZ4z1lJw26sxcYWCodUkq40PkpUcAjVkrcV7BOA9ZcvX61rm72FQZR8bGyWlwQJNnX9YwGQSxp5vPWu*1796873987801*2dcea80c85317c7d137ec35c6a94846ff7d80c3fa5717ce18036a4205b695986*KaFf1BTss6vCXq96pM6K1FAH_4cvA3vLEhe4mTYUdz8%7E2&authorization_session_id=01M9F00033YP8SJT6Z85D85ZCN
- group: company
  title: ''
  type: Newsroom
  url: https://lumalabs.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lumalabs.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lumalabs.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agents.lumalabs.ai/guides/quickstart/
- group: commercial
  href: https://artifacts.apis.io/luma-labs/plans/luma-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luma-labs-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://lumalabs.ai
- group: operate
  href: https://artifacts.apis.io/luma-labs/rate-limits/luma-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/luma-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/luma-labs/finops/luma-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/luma-labs-finops.yml
- group: agent
  href: https://artifacts.apis.io/luma-labs/agentic-access/luma-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/luma-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/luma-labs/security/luma-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luma-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/luma-labs/authentication/luma-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luma-labs-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lumalabs.ai
- group: company
  title: ''
  type: Blog
  url: https://lumalabs.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumalabs
- group: commercial
  title: ''
  type: Pricing
  url: https://lumalabs.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumalabs.ai/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumalabs.ai/legal/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/LumaLabsAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/luma-ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/lumalabs
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lumalabs.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/luma-labs/terms/luma-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luma-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luma-labs/privacy/luma-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luma-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luma-labs/eligibility/luma-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luma-labs-eligibility.yml
created: '2026-05-23'
description: Luma AI is a generative media company best known for Dream Machine, a family of image and video models including Ray (video), Photon and Photon Flash (image). The Dream Machine API gives developers access to text-to-video, image-to-video, image generation, upscaling, video modification with style transfer, reframing, audio attachment, and concept controls. Luma serves creators, agencies, and product teams building generative media features, and monetizes through consumer subscription tiers (Plus, Pro, Ultra), team and enterprise plans, and a credit-based developer API. It focuses on AI‑driven content creation, offering tools for visual storytelling, marketing assets, and creative workflows.
finops:
- has_sources: false
  method: generated
  name: Luma AI Finops
  primary_unit: ''
  service_category: API
  slug: luma-labs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luma-labs.png
json_schemas:
- name: GenerationRequest
  property_count: 10
  slug: luma-labs-generation-request
- name: Generation
  property_count: 8
  slug: luma-labs-generation
- name: ImageGenerationRequest
  property_count: 12
  slug: luma-labs-image-generation-request
- name: ListGenerationResponse
  property_count: 5
  slug: luma-labs-list-generation-response
- name: ModifyVideoRequest
  property_count: 7
  slug: luma-labs-modify-video-request
- name: ReframeImageRequest
  property_count: 15
  slug: luma-labs-reframe-image-request
- name: ReframeVideoRequest
  property_count: 15
  slug: luma-labs-reframe-video-request
jsonld:
- class_count: 30
  name: Luma Labs Context
  property_count: 52
  slug: luma-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at luma.ai requiring OAuth.
  name: Luma AI MCP Server
  slug: luma-labs-mcp-yml
modified: '2026-05-23'
name: Luma AI
nav: Providers
network: true
overview: 'Luma AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Credits API, Generations API, Ping API, and 5 more. Tagged areas include Artificial Intelligence, Generative AI, Video, Image, and Video Generation.


  The Luma AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Luma AI''s developer surface includes changelog, signup flow, API reference, getting-started guide, authentication, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: Luma AI Plans Pricing
  plan_count: 1
  slug: luma-labs-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Luma AI Rate Limits
  slug: luma-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Luma AI API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 6
  slug: luma-labs-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 17.9
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.89
  coverage:
    artifact_dirs: 38
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.6
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 23.8
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/luma-labs/luma-labs-2026-06-20T184752.png
security:
- kind: authentication
  name: Luma AI Authentication
  slug: luma-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Luma AI Domain Security
  slug: luma-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: luma-labs-create-and-enhance-generation
  slug: luma-labs-create-and-enhance-generation
- name: luma-labs-image-generation-and-reframe
  slug: luma-labs-image-generation-and-reframe
- name: luma-labs-video-generation-workflow
  slug: luma-labs-video-generation-workflow
slug: luma-labs
tags:
- Artificial Intelligence
- Generative AI
- Video
- Image
- Video Generation
- Image-to-Video
- Upscaling
- Reframing
- Dream Machine
- Ray
- Photon
- Creative Tools
website: https://lumalabs.ai
---
