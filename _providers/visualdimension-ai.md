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
  band_gated_from: agent-native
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: VisualDimension Agentic Access
  operation_count: 5
  slug: visualdimension-ai-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP) for creating and managing audio-to-video content from AI agents. Offered as an OAuth variant (Amazon Cognito, browser login) and an API-key variant that take
  name: VisualDimension MCP Server
  slug: visualdimension-mcp-server
- baseURL: https://api.visualdimension.ai/v1
  baseurl_source: declared
  description: The register_audio_api_tag API from VisualDimension, for register_audio_api_tag.
  name: VisualDimension Register Audio API Tag API
  slug: visualdimension-ai-register-audio-api-tag-api
- baseURL: https://api.visualdimension.ai/v1
  baseurl_source: declared
  description: The videos_data_api_tag API from VisualDimension, for videos_data_api_tag.
  name: VisualDimension Videos Data API Tag API
  slug: visualdimension-ai-videos-data-api-tag-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/visualdimension-ai/agentic-access/visualdimension-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visualdimension-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/visualdimension-ai/plans/visualdimension-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visualdimension-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/rules/visualdimension-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/visualdimension-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/json-ld/visualdimension-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/visualdimension-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/vocabulary/visualdimension-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/visualdimension-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/data-model/visualdimension-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visualdimension-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/conventions/visualdimension-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/visualdimension-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/lifecycle/visualdimension-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/visualdimension-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/errors/visualdimension-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visualdimension-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visualdimension-ai/conformance/visualdimension-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visualdimension-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/visualdimension-ai/llms/visualdimension-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visualdimension-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/visualdimension-ai/mcp/visualdimension-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/visualdimension-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/visualdimension-ai/well-known/visualdimension-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visualdimension-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/visualdimension-ai/hosts/visualdimension-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/visualdimension-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/visualdimension-ai/integrations/visualdimension-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/visualdimension-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/visualdimension-ai/vendors/visualdimension-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/visualdimension-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://app.visualdimension.ai/playground
- group: auth
  href: https://artifacts.apis.io/visualdimension-ai/authentication/visualdimension-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visualdimension-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/visualdimension-ai/security/visualdimension-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visualdimension-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visualdimension.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://visualdimension.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://visualdimension.ai/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://visualdimension.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.visualdimension.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visualdimension.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visualdimension.ai/privacy/
- group: company
  title: ''
  type: About
  url: https://visualdimension.ai/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/visualdimension-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://visualdimension.ai/privacy/
created: '2026-12-24'
description: VisualDimension (VisualDimension.ai) is an automated audio-to-video creation and CDN streaming platform. It turns narration audio such as podcasts, lectures, audiobooks and documentary-style recordings into 720p MP4 videos by matching the spoken content with relevant images and video clips from a licensed media library, then adding transitions and image motion effects. Videos can be downloaded or streamed as adaptive HLS through an embeddable player with viewer analytics. The pipeline is exposed through a REST API and a hosted remote MCP server offered with OAuth or API-key authentication.
jsonld:
- class_count: 120
  name: Visualdimension Ai Context
  property_count: 16
  slug: visualdimension-ai-context
layout: provider
mcp_servers:
- description: ''
  name: VisualDimension MCP Server
  slug: mcp
modified: '2026-12-24'
name: VisualDimension
nav: Providers
network: true
overview: 'VisualDimension publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Register Audio API Tag API, Videos Data API Tag API, and 1 more. Tagged areas include Company, Video, Audio To Video, Video Generation, and Media.


  The VisualDimension catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VisualDimension''s developer surface includes sandbox, authentication, documentation, API reference, pricing, and 24 more developer resources.'
plans:
- name: VisualDimension Plans Pricing
  plan_count: 3
  slug: visualdimension-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: VisualDimension Rate Limits
  slug: visualdimension-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: VisualDimension API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: visualdimension-ai-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 34.9
    discoverability: 71.7
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VisualDimension Authentication
  slug: visualdimension-ai-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: VisualDimension Domain Security
  slug: visualdimension-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: visualdimension-ai
tags:
- Company
- Video
- Audio To Video
- Video Generation
- Media
- Streaming
- CDN
- Generative AI
- MCP
website: https://visualdimension.ai/
---
