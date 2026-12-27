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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Rainbrand Agentic Access
  operation_count: 53
  slug: rainbrand-agentic-access
  summary_line: 53 operations · 31 acting
api_count: 2
apis:
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Inspect the authenticated account — profile, credit balance, and accessible workspaces.
  name: Rainbrand Account API
  slug: rainbrand-account-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Manage brands and brand identity.
  name: Rainbrand Brands API
  slug: rainbrand-brands-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Generate, edit, and retrieve images.
  name: Rainbrand Images API
  slug: rainbrand-images-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Retrieve and manage audio files.
  name: Rainbrand Audio API
  slug: rainbrand-audio-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Get brand guidance and selected assets for a specific task.
  name: Rainbrand Briefs API
  slug: rainbrand-briefs-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Report problems and observations about Rainbrand.
  name: Rainbrand Feedback API
  slug: rainbrand-feedback-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Create and retrieve model generations.
  name: Rainbrand Generations API
  slug: rainbrand-generations-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Add, list, and remove a brand's images, video, and audio.
  name: Rainbrand Library API
  slug: rainbrand-library-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Find available models and check their inputs.
  name: Rainbrand Models API
  slug: rainbrand-models-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Check an asset against a brand's color, typography, logo, and copy guidance.
  name: Rainbrand Reviews API
  slug: rainbrand-reviews-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Stage private local files for brand sources, the Library, and other supported operations.
  name: Rainbrand Uploads API
  slug: rainbrand-uploads-api
- baseURL: https://www.rainbrand.com/api/v1
  baseurl_source: declared
  description: Retrieve and manage video files.
  name: Rainbrand Videos API
  slug: rainbrand-videos-api
artifact_total: 31
collections:
- collection_type: open
  name: Rainbrand Account API
  slug: open-rainbrand-account-api
- collection_type: open
  name: Rainbrand Brands API
  slug: open-rainbrand-brands-api
- collection_type: open
  name: Rainbrand Images API
  slug: open-rainbrand-images-api
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.rainbrand.com/changelog/
- group: commercial
  href: https://artifacts.apis.io/rainbrand/finops/rainbrand-finops.yml
  title: ''
  type: FinOps
  url: finops/rainbrand-finops.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/rules/rainbrand-rules.yml
  title: ''
  type: Spectral
  url: rules/rainbrand-rules.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/json-ld/rainbrand-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rainbrand-context.jsonld
- group: design
  href: https://artifacts.apis.io/rainbrand/vocabulary/rainbrand-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rainbrand-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/conventions/rainbrand-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rainbrand-conventions.yml
- group: other
  href: https://artifacts.apis.io/rainbrand/a2a/rainbrand-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rainbrand-a2a.yml
- group: other
  href: https://artifacts.apis.io/rainbrand/hosts/rainbrand-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rainbrand-hosts.yml
- group: build
  href: https://artifacts.apis.io/rainbrand/integrations/rainbrand-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rainbrand-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rainbrand/vendors/rainbrand-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rainbrand-vendors.yml
- group: build
  href: https://artifacts.apis.io/rainbrand/packages/rainbrand-packages.yml
  title: ''
  type: SDKs
  url: packages/rainbrand-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rainbrand.com/blog/
- group: other
  href: https://artifacts.apis.io/rainbrand/capabilities/rainbrand-capability-edges.yml
  title: Rainbrand Business Capability Map
  type: CapabilityMap
  url: capabilities/rainbrand-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.rainbrand.com/
- group: other
  href: https://artifacts.apis.io/rainbrand/overlays/rainbrand-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rainbrand-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rainbrand/agentic-access/rainbrand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainbrand-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rainbrand/security/rainbrand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainbrand-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rainbrand.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rainbrand.com/api-reference/account/get-account
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rainbrand.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rainbrand.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.rainbrand.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rainbrand.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rainbrand.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/rncVAMSQ9f
- group: operate
  title: ''
  type: FAQ
  url: https://www.rainbrand.com/faq/
- group: other
  title: ''
  type: X
  url: https://x.com/rainbrandai
- group: agent
  title: Hosted MCP server (provider)
  type: MCPServer
  url: https://mcp.rainbrand.com/mcp
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://www.rainbrand.com/api/v1/spec.json
- group: company
  title: ''
  type: Careers
  url: https://www.rainbrand.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rainbrand/
- group: agent
  href: https://artifacts.apis.io/rainbrand/mcp/rainbrand-mcp.yml
  title: Rainbrand MCP Server
  type: MCPServer
  url: mcp/rainbrand-mcp.yml
- group: build
  href: https://artifacts.apis.io/rainbrand/mcp/rainbrand-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rainbrand-tool-crosswalk.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rainbrandai
- group: start
  title: ''
  type: SignUp
  url: https://www.rainbrand.com/auth/sign-up
- group: agent
  href: https://artifacts.apis.io/rainbrand/llms/rainbrand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainbrand-llms.txt
- group: agent
  href: https://artifacts.apis.io/rainbrand/well-known/rainbrand-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rainbrand-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rainbrand/authentication/rainbrand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainbrand-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rainbrand/scopes/rainbrand-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rainbrand-scopes.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/conventions/rainbrand-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rainbrand-conventions.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/errors/rainbrand-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rainbrand-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/lifecycle/rainbrand-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rainbrand-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rainbrand/conformance/rainbrand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainbrand-conformance.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rainbrand.com
- group: design
  href: https://artifacts.apis.io/rainbrand/data-model/rainbrand-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rainbrand-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rainbrand/rate-limits/rainbrand-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rainbrand-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rainbrand/plans/rainbrand-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainbrand-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/rainbrand/packages/rainbrand-packages.yml
  title: ''
  type: Packages
  url: packages/rainbrand-packages.yml
- group: agent
  href: https://artifacts.apis.io/rainbrand/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rainbrand/terms/rainbrand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rainbrand-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rainbrand/privacy/rainbrand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rainbrand-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rainbrand/eligibility/rainbrand-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rainbrand-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rainbrand/ai-preferences/rainbrand-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rainbrand-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rainbrand/data-license/rainbrand-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rainbrand-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rainbrandai/rainbrand-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.trybloom.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.trybloom.ai/.well-known/skills/index.json
created: '2026-07-17'
description: Rainbrand is the brand layer for agents. It turns a brand's identity, guidance, and assets into shared context that agents and products can use. That context evolves with the brand, alongside the tools where it is created and managed. Starting with websites, social media, and files, Rainbrand develops and maintains versioned brand context. Through MCP or the API, connected agents and products can retrieve and update that context, then apply it to images, websites, slides, video, copy, and other brand work. Formerly Bloom (trybloom.ai); renamed Rainbrand on October 15, 2026.
finops:
- has_sources: true
  method: derived
  name: Rainbrand Finops
  primary_unit: 5,000 credits
  service_category: ''
  slug: rainbrand-finops
  template: false
image: https://www.rainbrand.com/opengraph-image.png
jsonld:
- class_count: 120
  name: Rainbrand Context
  property_count: 5
  slug: rainbrand-context
layout: provider
mcp_servers:
- description: ''
  name: Hosted MCP server (provider)
  slug: hosted-mcp-server-provider
modified: '2026-08-13'
name: Rainbrand
nav: Providers
network: true
overview: 'Rainbrand publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Brands API, Images API, and 9 more. Tagged areas include Company, Brand Management, Image Generation, Artificial Intelligence, and Agents.


  The Rainbrand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rainbrand''s developer surface includes changelog, engineering blog, documentation, API reference, getting-started guide, pricing, support, and 50 more developer resources.'
plans:
- name: Rainbrand Plans Pricing
  plan_count: 7
  slug: rainbrand-plans-pricing
- name: Rainbrand Price Estimates
  plan_count: 0
  slug: rainbrand-price-estimates
random_paper: 25
rate_limits:
- limit_count: 1
  name: Rainbrand Rate Limits
  slug: rainbrand-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Rainbrand API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: rainbrand-rules
scopes:
- name: Rainbrand Scopes
  scope_count: 2
  slug: rainbrand-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 17.9
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.84
  coverage:
    artifact_dirs: 39
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rainbrand/rainbrand-2026-08-17T082456.png
security:
- kind: authentication
  name: Rainbrand Authentication
  slug: rainbrand-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Rainbrand Domain Security
  slug: rainbrand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: bloom
  slug: rainbrand-bloom-provider-skill
  url: https://artifacts.apis.io/rainbrand/skills/rainbrand-bloom-provider-skill.md
- name: Edit and adapt an image
  slug: rainbrand-edit-and-adapt-image
  url: https://artifacts.apis.io/rainbrand/skills/rainbrand-edit-and-adapt-image.md
- name: get-brand
  slug: rainbrand-get-brand
  url: https://artifacts.apis.io/rainbrand/skills/rainbrand-get-brand.md
- name: onboard-brand-and-generate
  slug: rainbrand-onboard-brand-and-generate
  url: https://artifacts.apis.io/rainbrand/skills/rainbrand-onboard-brand-and-generate.md
- name: reference-driven-generation
  slug: rainbrand-reference-driven-generation
  url: https://artifacts.apis.io/rainbrand/skills/rainbrand-reference-driven-generation.md
slug: rainbrand
tags:
- Company
- Brand Management
- Image Generation
- Artificial Intelligence
- Agents
- MCP
- Marketing
- Creative
website: https://www.rainbrand.com/
---
