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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: GenMagic Agentic Access
  operation_count: 16
  slug: genmagic-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 2
apis:
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Runs one turn of the GenMagic agent, which plans and executes multi-step generation work against the caller balance.
  name: GenMagic Agent API
  slug: genmagic-agent-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Text-to-speech and original music generation with any GenMagic speech or music model, billed per minute or per track from the prepaid balance.
  name: GenMagic Audio API
  slug: genmagic-audio-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Lists GenMagic model benchmarks and returns a single benchmark, for comparing models before choosing one.
  name: GenMagic Benchmarks API
  slug: genmagic-benchmarks-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: OpenAI-compatible image generation and editing across every GenMagic image model, including Nano Banana 2.1 and FLUX.
  name: GenMagic Images API
  slug: genmagic-images-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Lists the live GenMagic model catalog with ids, categories and prices, returns one model, and reports recent catalog changes.
  name: GenMagic Models API
  slug: genmagic-models-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Generates text, code, SVG graphics or full web pages with any GenMagic text model.
  name: GenMagic Text API
  slug: genmagic-text-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Returns usage and spend for the calling GenMagic API key against its balance.
  name: GenMagic Usage API
  slug: genmagic-usage-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Asynchronous video generation (Veo 3.1, Seedance, Wan 3.0, Runway and more), creating a job, list and poll jobs, and download the finished clip; charged once on completion, never on failure.
  name: GenMagic Videos API
  slug: genmagic-videos-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: Returns the current GenMagic billing offer, such as top-up bonuses, for showing an integration user how to add credit.
  name: GenMagic Billing API
  slug: genmagic-billing-api
- baseURL: https://genmagic.co/api/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions endpoint routing to any GenMagic text model with a single API key.
  name: GenMagic Chat Completions API
  slug: genmagic-chat-completions-api
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/genmagic/mcp/genmagic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/genmagic-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/genmagic/capabilities/genmagic-capability-edges.yml
  title: GenMagic Business Capability Map
  type: CapabilityMap
  url: capabilities/genmagic-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/genmagic/vocabulary/genmagic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genmagic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/mcp/genmagic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genmagic-mcp.yml
- group: build
  href: https://artifacts.apis.io/genmagic/integrations/genmagic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/genmagic-integration-edges.yml
- group: company
  title: ''
  type: About
  url: https://genmagic.co/about
- group: commercial
  title: ''
  type: LegalNotice
  url: https://genmagic.co/legal/notice
- group: operate
  title: ''
  type: Support
  url: https://genmagic.co/support
- group: agent
  title: ''
  type: x-llms-txt
  url: https://genmagic.co/llms.txt
- group: agent
  href: https://artifacts.apis.io/genmagic/agentic-access/genmagic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genmagic-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/genmagic/plans/genmagic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genmagic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genmagic/rules/genmagic-rules.yml
  title: ''
  type: Spectral
  url: rules/genmagic-rules.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genmagic/errors/genmagic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genmagic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genmagic/conformance/genmagic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genmagic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/llms/genmagic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genmagic-llms.txt
- group: other
  href: https://artifacts.apis.io/genmagic/a2a/genmagic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genmagic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/well-known/genmagic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genmagic-well-known.yml
- group: other
  href: https://artifacts.apis.io/genmagic/hosts/genmagic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genmagic-hosts.yml
- group: other
  href: https://artifacts.apis.io/genmagic/vendors/genmagic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genmagic-vendors.yml
- group: build
  href: https://artifacts.apis.io/genmagic/packages/genmagic-packages.yml
  title: ''
  type: SDKs
  url: packages/genmagic-packages.yml
- group: build
  href: https://artifacts.apis.io/genmagic/packages/genmagic-packages.yml
  title: ''
  type: Packages
  url: packages/genmagic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genmagic.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genmagic.co/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://genmagic.co/pricing
- group: start
  title: ''
  type: Login
  url: https://genmagic.co/login
- group: company
  title: ''
  type: Blog
  url: https://genmagic.co/blog
- group: auth
  href: https://artifacts.apis.io/genmagic/authentication/genmagic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genmagic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genmagic/security/genmagic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genmagic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genmagic.co
- group: docs
  title: ''
  type: Documentation
  url: https://genmagic.co/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://genmagic.co/get-api-key
- group: other
  title: ''
  type: x-apis-json
  url: https://genmagic.co/apis.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://genmagic.co/.well-known/skills/index.json
created: '2026-11-08'
description: GenMagic (O-mega Enterprise, Inc.) is a pay-as-you-go AI studio with an OpenAI-compatible REST API and a remote MCP server for 450+ live generative models, including Veo 3.1, Seedance 2.0 and 2.5, Wan 3.0, Grok Imagine, Runway, Nano Banana 2.1 and FLUX, covering text, images, speech, music and video. No subscription is required - a $0.50 starter credit is granted after email verification, one-time top-ups start at $5 and never expire, failed generations are never charged, and top-ups carry a 14-day refund window on unused credit; optional monthly plans add recurring credit.
image: https://genmagic.co/opengraph-image
layout: provider
mcp_servers:
- description: 'GenMagic''s Model Context Protocol server: generate text, images, speech, music, and video from one endpoint, billed against your GenMagic credit balance.'
  name: GenMagic MCP Server
  slug: genmagic-mcp-server
modified: '2026-12-06'
name: GenMagic
nav: Providers
network: true
overview: 'GenMagic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agent API, Audio API, Benchmarks API, and 7 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Media, and Subscription.


  The GenMagic catalog on APIs.io includes 1 Spectral governance ruleset.


  GenMagic''s developer surface includes support, pricing, engineering blog, authentication, documentation, getting-started guide, and 28 more developer resources.'
plans:
- name: GenMagic Plans Pricing
  plan_count: 5
  slug: genmagic-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: GenMagic API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: genmagic-rules
score:
  band: developing
  composite: 47.6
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
    base: 48.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.55
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 48.3
    discoverability: 81.7
    operational_transparency: 0.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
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
screenshot: https://apis.io/screenshots/genmagic/genmagic-2026-12-08T211657.png
security:
- kind: authentication
  name: GenMagic Authentication
  slug: genmagic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GenMagic Domain Security
  slug: genmagic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: genmagic-create-video-workflow
  slug: genmagic-create-video-workflow
  url: https://artifacts.apis.io/genmagic/skills/genmagic-create-video-workflow.md
slug: genmagic
tags:
- Company
- Artificial Intelligence
- Generative AI
- Media
- Subscription
- Pay-as-you-go
- OpenAI-Compatible
- MCP
website: https://genmagic.co
---
