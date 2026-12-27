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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://postojo.io/v1
  baseurl_source: declared
  description: Server-side REST API for generating images, video, music, speech, sound effects, audio-to-video and textured 3D models from the Postojo model catalog. Every paid request follows quote, approve, submit
  name: Postojo Developer API
  slug: postojo-developer-api
- description: 'Remote Model Context Protocol server that lets AI assistants such as Claude, ChatGPT, Claude Code and Codex use Postojo on a member''s behalf: list models, get quotes, generate images, video, voice, mu'
  name: Postojo MCP Server
  slug: postojo-mcp
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/postojo-io/rate-limits/postojo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postojo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postojo-io/plans/postojo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postojo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postojo-io/rules/postojo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/postojo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/postojo-io/json-ld/postojo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postojo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/postojo-io/vocabulary/postojo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postojo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postojo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postojo-io/data-model/postojo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postojo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/postojo-io/conventions/postojo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postojo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postojo-io/security/postojo-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/postojo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postojo-io/authentication/postojo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postojo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postojo-io/scopes/postojo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postojo-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://postojo.io/docs/api/api-guide-model-lifecycle
- group: design
  href: https://artifacts.apis.io/postojo-io/lifecycle/postojo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postojo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postojo-io/errors/postojo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postojo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postojo-io/conformance/postojo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postojo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postojo-io/llms/postojo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postojo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/postojo-io/mcp/postojo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/postojo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/postojo-io/mcp/postojo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postojo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/postojo-io/well-known/postojo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postojo-io-security.txt
- group: agent
  href: https://artifacts.apis.io/postojo-io/well-known/postojo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postojo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postojo-io/hosts/postojo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postojo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/postojo-io/integrations/postojo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postojo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postojo-io/vendors/postojo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postojo-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://postojo.io/
- group: auth
  href: https://artifacts.apis.io/postojo-io/security/postojo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postojo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postojo-io/security/postojo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postojo-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://postojo.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://postojo.io/docs/api/api-quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://postojo.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://postojo.io/help
- group: start
  title: ''
  type: SignUp
  url: https://postojo.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postojo.io/policy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postojo.io/policy/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postojo
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://postojo.io/policy/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postojo.io/policy/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://postojo.io/policy/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://postojo.io/api/mcp
  - status: 200
    url: https://postojo.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Postojo is an AI studio for creators that combines many third-party image, video, audio, voice, music and 3D models behind one account and one credit balance, with Films & Series planning, a Generation Studio and a timeline Editing Room. Developers can call the same model catalog through the Postojo Developer API at https://postojo.io/v1 (API-purpose keys, prepaid USD funds, signed quotes, job polling and private download links), and AI assistants can connect to the remote Postojo MCP server at https://mcp.postojo.io/mcp with OAuth sign-in.
image: https://postojo.io/static/assets/landing/postojo-home-share-card.jpg
json_schemas:
- name: GetV1LibraryGenerationsIdDownloadLinkResponse
  property_count: 5
  slug: postojo-io-get-v1-library-generations-id-download-link-response
- name: GetV1LibraryGenerationsUsageidDownloadLinkResponse
  property_count: 1
  slug: postojo-io-get-v1-library-generations-usageid-download-link-response
- name: GetV1Models3DSharesUsageidResponse2
  property_count: 4
  slug: postojo-io-get-v1-models3-dshares-usageid-response2
- name: PostV1Models3DSharesUsageidRequest2
  property_count: 2
  slug: postojo-io-post-v1-models3-dshares-usageid-request2
- name: PostV1Models3DSharesUsageidRevokeRequest2
  property_count: 2
  slug: postojo-io-post-v1-models3-dshares-usageid-revoke-request2
- name: PostV1QuotesTypeModelidResponse
  property_count: 5
  slug: postojo-io-post-v1-quotes-type-modelid-response
jsonld:
- class_count: 23
  name: Postojo Io Context
  property_count: 33
  slug: postojo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.postojo.io over streamable HTTP requiring OAuth; 326 tools listed.
  name: Postojo MCP Server
  slug: postojo-mcp-server
modified: '2026-12-25'
name: Postojo
nav: Providers
network: true
overview: 'Postojo is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Developer API, and 1 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Image Generation.


  The Postojo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postojo''s developer surface includes authentication, documentation, getting-started guide, pricing, support, signup flow, and 31 more developer resources.'
plans:
- name: Postojo Plans Pricing
  plan_count: 6
  slug: postojo-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 8
  name: Postojo Rate Limits
  slug: postojo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Postojo API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: postojo-io-rules
scopes:
- name: Postojo Scopes
  scope_count: 2
  slug: postojo-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.64
      facet: regulatory
      mean: 17.9
      score: 48.8
      weight: 0.15
    base: 45.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    conformance: derived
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
    score: 48.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Postojo Authentication
  slug: postojo-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Postojo Domain Security
  slug: postojo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postojo Vulnerability Disclosure
  slug: postojo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: postojo-quoted-generation
  slug: postojo-io-quoted-generation
  url: https://artifacts.apis.io/postojo-io/skills/postojo-io-quoted-generation.md
- name: postojo-share-3d-model
  slug: postojo-io-share-3d-model
  url: https://artifacts.apis.io/postojo-io/skills/postojo-io-share-3d-model.md
slug: postojo-io
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Image Generation
- Audio
- 3D Models
- MCP
- Media
- Creators
website: https://postojo.io/
---
