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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: AI Photo Studio Agentic Access
  operation_count: 15
  slug: photoaistudio-com-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://www.photoaistudio.com
  baseurl_source: declared
  description: Authenticated account and prediction-status endpoints.
  name: AI Photo Studio Account API
  slug: photoaistudio-com-account-api
- baseURL: https://www.photoaistudio.com
  baseurl_source: declared
  description: Agentic-commerce product feed and checkout (ACP / UCP).
  name: AI Photo Studio Commerce API
  slug: photoaistudio-com-commerce-api
- baseURL: https://www.photoaistudio.com
  baseurl_source: declared
  description: Unauthenticated read endpoints for capability, theme, and product discovery.
  name: AI Photo Studio Discovery API
  slug: photoaistudio-com-discovery-api
- baseURL: https://www.photoaistudio.com
  baseurl_source: declared
  description: Authenticated endpoints that spend credits to create or edit media.
  name: AI Photo Studio Generation API
  slug: photoaistudio-com-generation-api
- baseURL: https://www.photoaistudio.com
  baseurl_source: declared
  description: Hosted Model Context Protocol server and its OAuth 2.1 authorization endpoints.
  name: AI Photo Studio MCP API
  slug: photoaistudio-com-mcp-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/photoaistudio-com/capabilities/photoaistudio-com-capability-edges.yml
  title: AI Photo Studio Business Capability Map
  type: CapabilityMap
  url: capabilities/photoaistudio-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/photoaistudio-com/agentic-access/photoaistudio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photoaistudio-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/photoaistudio-com/plans/photoaistudio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoaistudio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photoaistudio-com/rules/photoaistudio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/photoaistudio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/photoaistudio-com/json-ld/photoaistudio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/photoaistudio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/photoaistudio-com/vocabulary/photoaistudio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/photoaistudio-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/photoaistudio-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/photoaistudio-com/data-model/photoaistudio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/photoaistudio-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/photoaistudio-com/errors/photoaistudio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/photoaistudio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/photoaistudio-com/conformance/photoaistudio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photoaistudio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photoaistudio-com/llms/photoaistudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoaistudio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/photoaistudio-com/a2a/photoaistudio-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/photoaistudio-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/photoaistudio-com/mcp/photoaistudio-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photoaistudio-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photoaistudio-com/well-known/photoaistudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photoaistudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/photoaistudio-com/hosts/photoaistudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/photoaistudio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/photoaistudio-com/vendors/photoaistudio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/photoaistudio-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.photoaistudio.com/login
- group: auth
  href: https://artifacts.apis.io/photoaistudio-com/scopes/photoaistudio-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photoaistudio-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/photoaistudio-com/authentication/photoaistudio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoaistudio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photoaistudio-com/security/photoaistudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoaistudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoaistudio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.photoaistudio.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.photoaistudio.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.photoaistudio.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.photoaistudio.com/privacy-policy
created: '2026-11-20'
description: AI Photo Studio provides a free AI-powered photoshoot and video generation platform. Users can create professional headshots, clothing try‑on, avatar and thumbnail generators, video UGC, and image‑to‑video transformations. The service offers various plans, a free tier, and tools for photo restoration, face swap, and hairstyle changes, targeting creators, marketers, and businesses seeking AI‑enhanced visual content.
image: https://www.photoaistudio.com/structure/og-image.jpg
json_schemas:
- name: Account
  property_count: 2
  slug: photoaistudio-com-account
- name: Capabilities
  property_count: 4
  slug: photoaistudio-com-capabilities
- name: PredictionList
  property_count: 1
  slug: photoaistudio-com-prediction-list
- name: Prediction
  property_count: 4
  slug: photoaistudio-com-prediction
- name: ProductFeed
  property_count: 2
  slug: photoaistudio-com-product-feed
- name: ThemeList
  property_count: 1
  slug: photoaistudio-com-theme-list
jsonld:
- class_count: 10
  name: Photoaistudio Com Context
  property_count: 26
  slug: photoaistudio-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.photoaistudio.com.
  name: AI Photo Studio MCP Server
  slug: photoaistudio-com-mcp-yml
modified: '2026-11-20'
name: AI Photo Studio
nav: Providers
network: true
overview: 'AI Photo Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Commerce API, Discovery API, and 2 more. Tagged areas include Artificial Intelligence, Photos, Image Generation, Video, and Marketing.


  The AI Photo Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Photo Studio''s developer surface includes authentication, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: AI Photo Studio Plans Pricing
  plan_count: 2
  slug: photoaistudio-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: AI Photo Studio API Rules
  rule_count: 76
  severity_counts:
    error: 71
    hint: 0
    info: 3
    warn: 2
  slug: photoaistudio-com-rules
scopes:
- name: AI Photo Studio Scopes
  scope_count: 2
  slug: photoaistudio-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 17.9
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.67
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AI Photo Studio Authentication
  slug: photoaistudio-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: AI Photo Studio Domain Security
  slug: photoaistudio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: photoaistudio-com-mcp-call
  slug: photoaistudio-com-mcp-call
  url: https://artifacts.apis.io/photoaistudio-com/skills/photoaistudio-com-mcp-call.md
slug: photoaistudio-com
tags:
- Artificial Intelligence
- Photos
- Image Generation
- Video
- Marketing
website: https://photoaistudio.com/
---
