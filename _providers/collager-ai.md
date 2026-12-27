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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Collager.ai Agentic Access
  operation_count: 13
  slug: collager-ai-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.collager.ai/v1
  baseurl_source: declared
  description: The account API from Collager.ai — 1 operation(s) for account.
  name: Collager.ai Account API
  slug: collager-ai-account-api
- baseURL: https://api.collager.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The collages API from Collager.ai — 4 operation(s) for collages.
  name: Collager.ai Collages API
  slug: collager-ai-collages-api
- baseURL: https://api.collager.ai/v1
  baseurl_source: declared
  description: The mosaics API from Collager.ai — 6 operation(s) for mosaics.
  name: Collager.ai Mosaics API
  slug: collager-ai-mosaics-api
artifact_total: 19
asyncapis:
- description: ''
  name: Collager Ai Webhooks
  slug: collager-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/collager-ai/integrations/collager-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/collager-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/collager-ai/agentic-access/collager-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collager-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/collager-ai/rate-limits/collager-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/collager-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/collager-ai/plans/collager-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collager-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/rules/collager-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/collager-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/json-ld/collager-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/collager-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/collager-ai/vocabulary/collager-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collager-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/collager-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/asyncapi/collager-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/collager-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/data-model/collager-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/collager-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/conventions/collager-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/collager-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/conventions/collager-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collager-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/collager-ai/sandbox/collager-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/collager-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/lifecycle/collager-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collager-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/errors/collager-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collager-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/collager-ai/conformance/collager-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collager-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/collager-ai/overlays/collager-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collager-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/collager-ai/llms/collager-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collager-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/collager-ai/a2a/collager-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/collager-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/collager-ai/mcp/collager-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/collager-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/collager-ai/mcp/collager-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collager-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/collager-ai/hosts/collager-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collager-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/collager-ai/authentication/collager-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/collager-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/collager-ai/security/collager-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collager-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collager.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://collager.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://collager.ai/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://collager.ai/buynow.php
- group: start
  title: ''
  type: SignUp
  url: https://collager.ai/signup.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collager.ai/terms-of-service.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collager.ai/privacy-policy.php
- group: operate
  title: ''
  type: Support
  url: mailto:support@collager.ai
- group: other
  href: https://artifacts.apis.io/collager-ai/privacy/collager-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collager-ai-privacy-policy.yml
created: '2026-11-04'
description: Collager.ai is an online AI photo mosaic and collage maker that recreates one main photo from hundreds of smaller real photos and builds shape collages (heart, number, word, star) from a user's own pictures. A watermarked preview is free and high-resolution files are unlocked with credits. For developers and AI agents it publishes a Photo Mosaic & Collage REST API with asynchronous jobs, an OpenAPI description, an llms.txt index and a no-key MCP server for ChatGPT and Claude.
image: https://collager.ai/images/home-v2/og-home-1200x630.jpg
json_schemas:
- name: Collage
  property_count: 16
  slug: collager-ai-collage
- name: CreateCollageRequest
  property_count: 7
  slug: collager-ai-create-collage-request
- name: CreateMosaicRequest
  property_count: 11
  slug: collager-ai-create-mosaic-request
- name: Layout
  property_count: 7
  slug: collager-ai-layout
- name: Mosaic
  property_count: 23
  slug: collager-ai-mosaic
jsonld:
- class_count: 9
  name: Collager Ai Context
  property_count: 53
  slug: collager-ai-context
layout: provider
mcp_servers:
- description: Official hosted MCP server from Collager.ai (Streamable HTTP, no sign-in) for building shape photo collages and starting photo mosaics from ChatGPT, Claude and other MCP clients.
  name: Collager.ai MCP Server
  slug: collager-ai-mcp-server
modified: '2026-11-04'
name: Collager.ai
nav: Providers
network: true
overview: 'Collager.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Collages API, and Mosaics API. Tagged areas include Company, Photo Mosaic, Photo Collage, Image Generation, and Artificial Intelligence.


  The Collager.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Collager.ai''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: Collager.ai Plans Pricing
  plan_count: 4
  slug: collager-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Collager.ai Rate Limits
  slug: collager-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Collager.ai API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: collager-ai-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.11
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Collager.ai Authentication
  slug: collager-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Collager.ai Domain Security
  slug: collager-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: make-shape-collage
  slug: collager-ai-make-shape-collage
  url: https://artifacts.apis.io/collager-ai/skills/collager-ai-make-shape-collage.md
- name: photo-mosaic
  slug: collager-ai-photo-mosaic
  url: https://artifacts.apis.io/collager-ai/skills/collager-ai-photo-mosaic.md
slug: collager-ai
tags:
- Company
- Photo Mosaic
- Photo Collage
- Image Generation
- Artificial Intelligence
- MCP
- Photography
website: https://collager.ai/
---
