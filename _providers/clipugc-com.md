---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: ClipUGC Agentic Access
  operation_count: 33
  slug: clipugc-com-agentic-access
  summary_line: 33 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: AI influencers. Each keeps the same face in every look and clip.
  name: ClipUGC Characters API
  slug: clipugc-com-characters-api
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Short vertical videos of a character, made from a look.
  name: ClipUGC Clips API
  slug: clipugc-com-clips-api
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Your account, balance, prices and credit packs.
  name: ClipUGC Credits API
  slug: clipugc-com-credits-api
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: 'The video you post: a clip, your app screen recording and a hook line.'
  name: ClipUGC Finished videos API
  slug: clipugc-com-finished-videos-api
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  description: Text lines that sit on top of a finished video.
  name: ClipUGC Hooks API
  slug: clipugc-com-hooks-api
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  description: Pictures of a character. A look is what a clip animates.
  name: ClipUGC Looks API
  slug: clipugc-com-looks-api
- baseURL: https://clipugc.com/api/v2
  baseurl_source: declared
  description: Send large files straight to storage, then pass the key to another endpoint.
  name: ClipUGC Uploads API
  slug: clipugc-com-uploads-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/clipugc-com/capabilities/clipugc-com-capability-edges.yml
  title: ClipUGC Business Capability Map
  type: CapabilityMap
  url: capabilities/clipugc-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clipugc-com/agentic-access/clipugc-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clipugc-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clipugc-com/rate-limits/clipugc-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clipugc-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clipugc-com/plans/clipugc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipugc-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/rules/clipugc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clipugc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/json-ld/clipugc-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipugc-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipugc-com/vocabulary/clipugc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipugc-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clipugc-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/data-model/clipugc-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipugc-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/clipugc-com/cli/clipugc-com-cli.yml
  title: ''
  type: CLI
  url: cli/clipugc-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/clipugc-com/changelog/clipugc-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clipugc-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/conventions/clipugc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipugc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/lifecycle/clipugc-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipugc-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/errors/clipugc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipugc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clipugc-com/conformance/clipugc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipugc-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/clipugc-com/overlays/clipugc-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clipugc-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clipugc-com/llms/clipugc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipugc-com-llms.txt
- group: build
  href: https://artifacts.apis.io/clipugc-com/mcp/clipugc-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clipugc-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clipugc-com/well-known/clipugc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipugc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipugc-com/hosts/clipugc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipugc-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipugc-com/integrations/clipugc-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clipugc-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clipugc-com/vendors/clipugc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clipugc-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/clipugc-com/packages/clipugc-com-packages.yml
  title: ''
  type: SDKs
  url: packages/clipugc-com-packages.yml
- group: build
  href: https://artifacts.apis.io/clipugc-com/packages/clipugc-com-packages.yml
  title: ''
  type: Packages
  url: packages/clipugc-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/clipugc-com/authentication/clipugc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipugc-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://clipugc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clipugc.com/for/developers
- group: docs
  title: ''
  type: Documentation
  url: https://clipugc.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://clipugc.com/docs/api
- group: agent
  title: ''
  type: MCPServer
  url: https://clipugc.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://clipugc.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clipugc.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://clipugc.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clipugc
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/clipugc-api
- group: start
  title: ''
  type: SignUp
  url: https://clipugc.com/register
- group: start
  title: ''
  type: Login
  url: https://clipugc.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clipugc.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clipugc.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/clipugc-com/security/clipugc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipugc-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clipugc-com/terms/clipugc-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clipugc-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clipugc-com/privacy/clipugc-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clipugc-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clipugc-com/eligibility/clipugc-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clipugc-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clipugc-com/data-license/clipugc-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clipugc-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clipugc/ClipUGC-CLI
created: '2026-11-04'
description: 'ClipUGC is an AI UGC video generator for mobile apps: you describe an AI influencer once, the same face comes back in every video, and your app screen recording is placed inside the finished short vertical (TikTok-style) video. It offers a REST API (base URL https://clipugc.com/api/v2, with a published OpenAPI spec at https://clipugc.com/docs/api.json) for the Professional and Business plans, plus a clipugc CLI, an MCP server and a Claude Code plugin. Plans start at $14.99 a month, with free credits to start.'
image: https://clipugc.com/images/facebook-card.png
json_schemas:
- name: Account
  property_count: 8
  slug: clipugc-com-account
- name: Character
  property_count: 22
  slug: clipugc-com-character
- name: Clip
  property_count: 17
  slug: clipugc-com-clip
- name: CreateCharacter
  property_count: 46
  slug: clipugc-com-create-character
- name: FinishedVideo
  property_count: 12
  slug: clipugc-com-finished-video
- name: Look
  property_count: 14
  slug: clipugc-com-look
jsonld:
- class_count: 12
  name: Clipugc Com Context
  property_count: 102
  slug: clipugc-com-context
layout: provider
mcp_servers:
- description: ''
  name: ClipUGC MCP Server
  slug: mcp
modified: '2026-11-04'
name: ClipUGC
nav: Providers
network: true
overview: 'ClipUGC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Characters API, Clips API, Credits API, and 4 more. Tagged areas include Company, AI Video Generation, UGC, AI Influencers, and Mobile App Marketing.


  The ClipUGC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClipUGC''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: ClipUGC Plans Pricing
  plan_count: 6
  slug: clipugc-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: ClipUGC Rate Limits
  slug: clipugc-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ClipUGC API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: clipugc-com-rules
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.51
  coverage:
    artifact_dirs: 36
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 75.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClipUGC Authentication
  slug: clipugc-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ClipUGC Domain Security
  slug: clipugc-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: create-ai-influencer
  slug: clipugc-com-create-ai-influencer
  url: https://artifacts.apis.io/clipugc-com/skills/clipugc-com-create-ai-influencer.md
- name: make-ugc-video
  slug: clipugc-com-make-ugc-video
  url: https://artifacts.apis.io/clipugc-com/skills/clipugc-com-make-ugc-video.md
- name: track-credits
  slug: clipugc-com-track-credits
  url: https://artifacts.apis.io/clipugc-com/skills/clipugc-com-track-credits.md
slug: clipugc-com
tags:
- Company
- AI Video Generation
- UGC
- AI Influencers
- Mobile App Marketing
- Video
- MCP
- CLI
website: https://clipugc.com/
---
