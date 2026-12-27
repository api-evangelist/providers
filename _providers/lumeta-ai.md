---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 2
  name: Lumeta AI Agentic Access
  operation_count: 56
  slug: lumeta-ai-agentic-access
  summary_line: 56 operations · 30 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Account API from Lumeta AI — 1 operation(s) for account.
  name: Lumeta AI Account API
  slug: lumeta-ai-account-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Estimate API from Lumeta AI — 1 operation(s) for estimate.
  name: Lumeta AI Estimate API
  slug: lumeta-ai-estimate-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Files API from Lumeta AI — 3 operation(s) for files.
  name: Lumeta AI Files API
  slug: lumeta-ai-files-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Generations API from Lumeta AI — 4 operation(s) for generations.
  name: Lumeta AI Generations API
  slug: lumeta-ai-generations-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Lumeta API API from Lumeta AI — 1 operation(s) for lumeta api.
  name: Lumeta AI Lumeta API
  slug: lumeta-ai-lumeta-api-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Models API from Lumeta AI — 3 operation(s) for models.
  name: Lumeta AI Models API
  slug: lumeta-ai-models-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Openapi.json API from Lumeta AI — 1 operation(s) for openapi.json.
  name: Lumeta AI Openapi.json API
  slug: lumeta-ai-openapi-json-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Projects API from Lumeta AI — 8 operation(s) for projects.
  name: Lumeta AI Projects API
  slug: lumeta-ai-projects-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Shelves API from Lumeta AI — 3 operation(s) for shelves.
  name: Lumeta AI Shelves API
  slug: lumeta-ai-shelves-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Teams API from Lumeta AI — 9 operation(s) for teams.
  name: Lumeta AI Teams API
  slug: lumeta-ai-teams-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Voices API from Lumeta AI — 1 operation(s) for voices.
  name: Lumeta AI Voices API
  slug: lumeta-ai-voices-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The Webhook Endpoints API from Lumeta AI — 3 operation(s) for webhook endpoints.
  name: Lumeta AI Webhook Endpoints API
  slug: lumeta-ai-webhook-endpoints-api
- baseURL: https://api.lumeta.ai
  baseurl_source: declared
  description: The .well Known API from Lumeta AI — 2 operation(s) for .well known.
  name: Lumeta AI .well Known API
  slug: lumeta-ai-well-known-api
artifact_total: 27
asyncapis:
- description: ''
  name: Lumeta Ai Webhooks
  slug: lumeta-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lumeta-ai/capabilities/lumeta-ai-capability-edges.yml
  title: Lumeta AI Business Capability Map
  type: CapabilityMap
  url: capabilities/lumeta-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumeta-ai/agentic-access/lumeta-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumeta-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lumeta-ai/rules/lumeta-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lumeta-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lumeta-ai/json-ld/lumeta-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumeta-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumeta-ai/vocabulary/lumeta-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumeta-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lumeta-ai/asyncapi/lumeta-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lumeta-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lumeta-ai/data-model/lumeta-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumeta-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lumeta-ai/security/lumeta-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lumeta-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lumeta-ai/errors/lumeta-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumeta-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumeta-ai/conformance/lumeta-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumeta-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumeta-ai/mcp/lumeta-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lumeta-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lumeta-ai/well-known/lumeta-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumeta-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/lumeta-ai/well-known/lumeta-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumeta-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumeta-ai/hosts/lumeta-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumeta-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumeta-ai/vendors/lumeta-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumeta-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lumeta.ai/news
- group: start
  title: ''
  type: Login
  url: https://lumeta.ai/signin
- group: docs
  title: ''
  type: APIReference
  url: https://lumeta.ai/developers/docs/reference/
- group: auth
  href: https://artifacts.apis.io/lumeta-ai/authentication/lumeta-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumeta-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumeta-ai/security/lumeta-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumeta-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumeta-ai/security/lumeta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumeta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumeta.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lumeta.ai/developers/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lumeta.ai/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://lumeta.ai/subscription
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumeta.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumeta.ai/privacy
created: '2026-11-17'
description: Lumeta AI provides an all‑in‑one generative AI platform that creates images, videos, and audio from simple text prompts. Users can generate high‑quality visual and audio content, manage projects, and access a library of AI models through a unified API. The service offers credit‑based pricing, a free tier, and enterprise plans, emphasizing user ownership of generated content and privacy. Lumeta AI is operated by Lumeta AI LLC in Sheridan, Wyoming, United States.
image: https://lumeta.ai/images/social-previews/lumeta-ai.jpg
json_schemas:
- name: Account
  property_count: 5
  slug: lumeta-ai-account
- name: Estimate
  property_count: 7
  slug: lumeta-ai-estimate
- name: Generation
  property_count: 20
  slug: lumeta-ai-generation
- name: Model
  property_count: 16
  slug: lumeta-ai-model
- name: TeamRequest
  property_count: 15
  slug: lumeta-ai-team-request
- name: Team
  property_count: 13
  slug: lumeta-ai-team
jsonld:
- class_count: 17
  name: Lumeta Ai Context
  property_count: 93
  slug: lumeta-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at lumeta.ai.
  name: Lumeta AI MCP Server
  slug: lumeta-ai-mcp-yml
modified: '2026-11-17'
name: Lumeta AI
nav: Providers
network: true
overview: 'Lumeta AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Estimate API, Files API, and 10 more. Tagged areas include Artificial Intelligence, Generative AI, Image, Video, and Audio.


  The Lumeta AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lumeta AI''s developer surface includes API reference, authentication, documentation, pricing, and 23 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Lumeta AI API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: lumeta-ai-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 37.2
    discoverability: 80.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumeta-ai/lumeta-ai-2026-12-08T225526.png
security:
- kind: authentication
  name: Lumeta AI Authentication
  slug: lumeta-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lumeta AI Domain Security
  slug: lumeta-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lumeta AI Vulnerability Disclosure
  slug: lumeta-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lumeta-ai
tags:
- Artificial Intelligence
- Generative AI
- Image
- Video
- Audio
- Platform
website: https://lumeta.ai/
---
