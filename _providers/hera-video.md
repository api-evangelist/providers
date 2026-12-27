---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Hera Agentic Access
  operation_count: 3
  slug: hera-video-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets Claude, ChatGPT, Codex and other AI assistants make videos and work on Hera canvases; sign-in is OAuth with a Hera account or an API key for headless use.
  name: Hera MCP Server
  slug: hera-mcp-server
- baseURL: https://api.hera.video/v1
  baseurl_source: declared
  description: The Files API from Hera, for files.
  name: Hera Files API
  slug: hera-video-files-api
- baseURL: https://api.hera.video/v1
  baseurl_source: declared
  description: The Videos API from Hera, for videos.
  name: Hera Videos API
  slug: hera-video-videos-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/hera-video/agentic-access/hera-video-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hera-video-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hera-video/rate-limits/hera-video-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hera-video-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hera-video/rules/hera-video-rules.yml
  title: ''
  type: Spectral
  url: rules/hera-video-rules.yml
- group: design
  href: https://artifacts.apis.io/hera-video/json-ld/hera-video-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hera-video-context.jsonld
- group: design
  href: https://artifacts.apis.io/hera-video/vocabulary/hera-video-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hera-video-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hera-video/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hera-video/data-model/hera-video-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hera-video-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hera-video/changelog/hera-video-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hera-video-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hera-video/scopes/hera-video-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hera-video-scopes.yml
- group: design
  href: https://artifacts.apis.io/hera-video/lifecycle/hera-video-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hera-video-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hera-video/errors/hera-video-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hera-video-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hera-video/errors/hera-video-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hera-video-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hera-video/conformance/hera-video-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hera-video-conformance.yml
- group: other
  href: https://artifacts.apis.io/hera-video/overlays/hera-video-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hera-video-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hera-video/llms/hera-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hera-video-llms.txt
- group: other
  href: https://artifacts.apis.io/hera-video/a2a/hera-video-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hera-video-a2a.yml
- group: build
  href: https://artifacts.apis.io/hera-video/mcp/hera-video-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hera-video-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hera-video/mcp/hera-video-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hera-video-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hera-video/well-known/hera-video-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hera-video-well-known.yml
- group: other
  href: https://artifacts.apis.io/hera-video/hosts/hera-video-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hera-video-hosts.yml
- group: build
  href: https://artifacts.apis.io/hera-video/integrations/hera-video-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hera-video-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hera-video/vendors/hera-video-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hera-video-vendors.yml
- group: build
  href: https://artifacts.apis.io/hera-video/packages/hera-video-packages.yml
  title: ''
  type: SDKs
  url: packages/hera-video-packages.yml
- group: build
  href: https://artifacts.apis.io/hera-video/packages/hera-video-packages.yml
  title: ''
  type: Packages
  url: packages/hera-video-packages.yml
- group: auth
  href: https://artifacts.apis.io/hera-video/authentication/hera-video-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hera-video-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hera.video/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hera.video/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hera.video/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hera.video/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://app.hera.video/
- group: company
  title: ''
  type: Blog
  url: https://hera.video/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://hera.video/changelog
- group: operate
  title: ''
  type: Support
  url: mailto:support@hera.video
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hera-video
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hera.video/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hera.video/privacy
- group: auth
  title: ''
  type: Security
  url: https://hera.video/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://hera.video/trust
- group: auth
  href: https://artifacts.apis.io/hera-video/security/hera-video-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hera-video-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hera-video/security/hera-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hera-video-domain-security.yml
- group: other
  title: ''
  type: X
  url: https://x.com/heravideoapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heravideo
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/fb4wfvNdry
created: '2026-12-16'
description: Hera (Hera Video GmbH, Berlin; Y Combinator-backed, founded 2024) is an AI-native creative canvas for generating images, designs and editable AI motion graphics, where users direct multiple AI agents, refine layers and keep control of the output. Hera offers a REST API and an MCP server so developers and AI agents can generate motion graphics programmatically, with API keys managed from the developer settings of the Hera app.
image: https://hera.video/logo.png
json_schemas:
- name: CreateVideoInput
  property_count: 12
  slug: hera-video-create-video-input
- name: CreateVideoOutput
  property_count: 2
  slug: hera-video-create-video-output
- name: GetVideoResponse
  property_count: 4
  slug: hera-video-get-video-response
- name: UploadFileOutput
  property_count: 1
  slug: hera-video-upload-file-output
jsonld:
- class_count: 10
  name: Hera Video Context
  property_count: 23
  slug: hera-video-context
layout: provider
mcp_servers:
- description: Hera's official hosted MCP server (Streamable HTTP) for generating motion-graphics videos, working on canvases, brand kits, folders and uploads from AI assistants.
  name: Hera MCP Server
  slug: hera-mcp-server
modified: '2026-12-16'
name: Hera
nav: Providers
network: true
overview: 'Hera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Files API, Videos API, and 1 more. Tagged areas include Company, Artificial Intelligence, Video, Motion Graphics, and Generative AI.


  The Hera catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hera''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 36 more developer resources.'
plans:
- name: Hera Plans Pricing
  plan_count: 0
  slug: hera-video-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Hera Rate Limits
  slug: hera-video-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Hera API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: hera-video-rules
scopes:
- name: Hera Scopes
  scope_count: 3
  slug: hera-video-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 17.9
      score: 37.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.5
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 80.4
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Hera Authentication
  slug: hera-video-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Hera Domain Security
  slug: hera-video-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hera Trust Center
  slug: hera-video-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: hera-batch
  slug: hera-video-hera-batch
  url: https://artifacts.apis.io/hera-video/skills/hera-video-hera-batch.md
- name: hera-design
  slug: hera-video-hera-design
  url: https://artifacts.apis.io/hera-video/skills/hera-video-hera-design.md
- name: hera-start-here
  slug: hera-video-hera-start-here
  url: https://artifacts.apis.io/hera-video/skills/hera-video-hera-start-here.md
- name: hera-video
  slug: hera-video-hera-video
  url: https://artifacts.apis.io/hera-video/skills/hera-video-hera-video.md
slug: hera-video
tags:
- Company
- Artificial Intelligence
- Video
- Motion Graphics
- Generative AI
- Design
- MCP
website: https://hera.video/
---
