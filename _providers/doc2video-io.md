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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 43.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://doc2video.io/api/v1
  baseurl_source: declared
  description: 'REST API for doc2video: create video projects, add document/photo/text sources, run the asynchronous storyboard pipeline (script, keyframes, narration, preview, clips, assemble) as jobs, edit scenes, '
  name: doc2video API
  slug: doc2video-io-api
- description: 'Hosted remote MCP server (Streamable HTTP) exposing the doc2video workflow as tools for Claude, ChatGPT, Cursor, VS Code and any MCP client: create projects from text or public links, build and steer '
  name: Doc2Video MCP Server
  slug: doc2video-mcp
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/doc2video-io/rate-limits/doc2video-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doc2video-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doc2video-io/plans/doc2video-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doc2video-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/rules/doc2video-io-rules.yml
  title: ''
  type: Spectral
  url: rules/doc2video-io-rules.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/json-ld/doc2video-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doc2video-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/doc2video-io/vocabulary/doc2video-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doc2video-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doc2video-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/data-model/doc2video-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doc2video-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/doc2video-io/cli/doc2video-io-cli.yml
  title: ''
  type: CLI
  url: cli/doc2video-io-cli.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/conventions/doc2video-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doc2video-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/doc2video-io/authentication/doc2video-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doc2video-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doc2video-io/scopes/doc2video-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/doc2video-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/lifecycle/doc2video-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doc2video-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/errors/doc2video-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doc2video-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doc2video-io/conformance/doc2video-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doc2video-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/doc2video-io/mcp/doc2video-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/doc2video-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/doc2video-io/mcp/doc2video-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doc2video-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/doc2video-io/well-known/doc2video-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doc2video-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/doc2video-io/hosts/doc2video-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/doc2video-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/doc2video-io/integrations/doc2video-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/doc2video-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doc2video-io/vendors/doc2video-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/doc2video-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/doc2video-io/packages/doc2video-io-packages.yml
  title: ''
  type: SDKs
  url: packages/doc2video-io-packages.yml
- group: build
  href: https://artifacts.apis.io/doc2video-io/packages/doc2video-io-packages.yml
  title: ''
  type: Packages
  url: packages/doc2video-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/doc2video-io/security/doc2video-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doc2video-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doc2video.io/
- group: start
  title: ''
  type: SignUp
  url: https://doc2video.io/signup
- group: start
  title: ''
  type: Login
  url: https://doc2video.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doc2video.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doc2video.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://doc2video.io/connect-ai
- group: docs
  title: ''
  type: Documentation
  url: https://unpkg.com/doc2video@0.2.3/API.md
- group: commercial
  title: ''
  type: Pricing
  url: https://unpkg.com/doc2video@0.2.3/API.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://doc2video.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://doc2video.io/mcp
  - status: 200
    url: https://doc2video.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Doc2Video (doc2video.io) is an AI cinema studio that turns documents such as proposals, briefs, reports, PDFs, Word and PowerPoint files, plus photos, into narrated cinematic AI videos: it writes the script, generates keyframes, narration and AI video clips, and assembles the final MP4. Developers and agents drive it through a REST API (v1) with Bearer API keys and device login, a hosted remote MCP server at doc2video.io/mcp secured with OAuth 2.1, and the d2v CLI / stdio MCP server published on npm.'
image: https://doc2video.io/logo-512.png
json_schemas:
- name: GetProjectsIdEstimateResponse
  property_count: 7
  slug: doc2video-io-get-projects-id-estimate-response
- name: GetProjectsIdResponse
  property_count: 19
  slug: doc2video-io-get-projects-id-response
- name: PatchProjectsIdRequest
  property_count: 12
  slug: doc2video-io-patch-projects-id-request
- name: PatchProjectsIdResponse
  property_count: 19
  slug: doc2video-io-patch-projects-id-response
- name: PostProjectsRequest
  property_count: 12
  slug: doc2video-io-post-projects-request
- name: PostProjectsResponse
  property_count: 19
  slug: doc2video-io-post-projects-response
jsonld:
- class_count: 46
  name: Doc2Video Io Context
  property_count: 92
  slug: doc2video-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at doc2video.io requiring OAuth; 27 tools listed.
  name: Doc2Video MCP Server
  slug: io-github-doc2video-d2v
modified: '2026-12-25'
name: Doc2Video
nav: Providers
network: true
overview: 'Doc2Video is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Generation, Generative AI, and Documents.


  The Doc2Video catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Doc2Video''s developer surface includes CLI, authentication, signup flow, getting-started guide, documentation, pricing, and 26 more developer resources.'
plans:
- name: Doc2Video Plans Pricing
  plan_count: 3
  slug: doc2video-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 8
  name: Doc2Video Rate Limits
  slug: doc2video-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Doc2Video API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: doc2video-io-rules
scopes:
- name: Doc2Video Scopes
  scope_count: 2
  slug: doc2video-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 17.9
      score: 29.5
      weight: 0.15
    base: 44.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Doc2Video Authentication
  slug: doc2video-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Doc2Video Domain Security
  slug: doc2video-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: doc2video-cli
  slug: doc2video-io-cli-provider
  url: https://artifacts.apis.io/doc2video-io/skills/doc2video-io-cli-provider.md
- name: make-video-from-document
  slug: doc2video-io-make-video-from-document
  url: https://artifacts.apis.io/doc2video-io/skills/doc2video-io-make-video-from-document.md
- name: purchase-and-download
  slug: doc2video-io-purchase-and-download
  url: https://artifacts.apis.io/doc2video-io/skills/doc2video-io-purchase-and-download.md
- name: steer-scenes
  slug: doc2video-io-steer-scenes
  url: https://artifacts.apis.io/doc2video-io/skills/doc2video-io-steer-scenes.md
slug: doc2video-io
tags:
- Company
- Artificial Intelligence
- Video Generation
- Generative AI
- Documents
- MCP
- Content Creation
website: https://doc2video.io/
---
