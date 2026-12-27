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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) exposing BugSmash project, version, folder, comment, reply and webhook tools to MCP clients, authorized with OAuth 2.1 Authorization Code flow with PKCE and '
  name: BugSmash MCP Server
  slug: bugsmash-mcp-server
- baseURL: https://api.bugsmash.io
  baseurl_source: declared
  description: BugSmash comments API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: BugSmash comments API
  slug: comments-api
- baseURL: https://api.bugsmash.io
  baseurl_source: declared
  description: BugSmash folders API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: BugSmash folders API
  slug: folders-api
- baseURL: https://api.bugsmash.io
  baseurl_source: declared
  description: BugSmash projects API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: BugSmash projects API
  slug: projects-api
- baseURL: https://api.bugsmash.io
  baseurl_source: declared
  description: BugSmash versions API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: BugSmash versions API
  slug: versions-api
- baseURL: https://api.bugsmash.io
  baseurl_source: declared
  description: BugSmash webhooks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: BugSmash webhooks API
  slug: webhooks-api
artifact_total: 44
asyncapis:
- description: ''
  name: Bugsmash Io Webhooks
  slug: bugsmash-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bugsmash-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/asyncapi/bugsmash-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bugsmash-io-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/bugsmash-io/plans/bugsmash-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bugsmash-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/rules/bugsmash-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bugsmash-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/json-ld/bugsmash-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bugsmash-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bugsmash-io/vocabulary/bugsmash-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bugsmash-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/data-model/bugsmash-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bugsmash-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/conventions/bugsmash-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bugsmash-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bugsmash-io/authentication/bugsmash-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bugsmash-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bugsmash-io/scopes/bugsmash-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bugsmash-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/lifecycle/bugsmash-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bugsmash-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/errors/bugsmash-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bugsmash-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bugsmash-io/conformance/bugsmash-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bugsmash-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bugsmash-io/llms/bugsmash-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bugsmash-io-llms.txt
- group: other
  href: https://artifacts.apis.io/bugsmash-io/a2a/bugsmash-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bugsmash-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/bugsmash-io/mcp/bugsmash-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bugsmash-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bugsmash-io/mcp/bugsmash-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bugsmash-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bugsmash-io/well-known/bugsmash-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bugsmash-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bugsmash-io/hosts/bugsmash-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bugsmash-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bugsmash-io/integrations/bugsmash-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bugsmash-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bugsmash-io/vendors/bugsmash-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bugsmash-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bugsmash-io/security/bugsmash-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bugsmash-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bugsmash.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bugsmash.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bugsmash.io/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.bugsmash.io/authentication
- group: company
  title: ''
  type: Blog
  url: https://bugsmash.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://bugsmash.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://bugsmash.io/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.bugsmash.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bugsmash.io/
- group: start
  title: ''
  type: Login
  url: https://tools.bugsmash.io/login
- group: start
  title: ''
  type: SignUp
  url: https://tools.bugsmash.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bugsmash.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bugsmash.io/privacy-policy/
- group: design
  title: ''
  type: Webhooks
  url: https://bugsmash.io/integrations/webhooks/
- group: build
  title: ''
  type: Integrations
  url: https://bugsmash.io/integrations/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bugsmash.io/privacy-policy/
created: '2026-12-24'
description: BugSmash is a visual review, annotation and approval platform that lets teams and their clients leave pinned, timestamped feedback on live websites, HTML, PDFs, images, video, audio, presentations, documents, emails, 3D and CAD files. It publishes a REST API (api.bugsmash.io/api/v2, X-API-Key auth) for folders, projects, versions, comments, replies and webhooks, HMAC-signed webhooks for comment events, and a hosted remote MCP server at api.bugsmash.io/mcp secured with OAuth 2.1 and PKCE so assistants such as Claude, ChatGPT, Cursor and Codex can read and act on review feedback.
image: https://bugsmash.io/og-images/og-home.jpg
json_schemas:
- name: DeleteApiV2FolderFolderidResponse
  property_count: 3
  slug: bugsmash-io-delete-api-v2-folder-folderid-response
- name: DeleteApiV2ProjectProjectidResponse
  property_count: 3
  slug: bugsmash-io-delete-api-v2-project-projectid-response
- name: DeleteApiV2VersionVersionidResponse
  property_count: 3
  slug: bugsmash-io-delete-api-v2-version-versionid-response
- name: GetApiV2CommentCommentidRepliesResponse
  property_count: 13
  slug: bugsmash-io-get-api-v2-comment-commentid-replies-response
- name: GetApiV2CommentCommentidResponse
  property_count: 23
  slug: bugsmash-io-get-api-v2-comment-commentid-response
- name: GetApiV2CommentsResponse
  property_count: 16
  slug: bugsmash-io-get-api-v2-comments-response
- name: GetApiV2FolderFolderidResponse
  property_count: 7
  slug: bugsmash-io-get-api-v2-folder-folderid-response
- name: GetApiV2FoldersResponse
  property_count: 3
  slug: bugsmash-io-get-api-v2-folders-response
- name: GetApiV2ProjectProjectidResponse
  property_count: 7
  slug: bugsmash-io-get-api-v2-project-projectid-response
- name: GetApiV2VersionVersionidResponse
  property_count: 23
  slug: bugsmash-io-get-api-v2-version-versionid-response
- name: GetApiV2VersionsResponse
  property_count: 3
  slug: bugsmash-io-get-api-v2-versions-response
- name: GetApiV2WebhooksResponse
  property_count: 3
  slug: bugsmash-io-get-api-v2-webhooks-response
- name: PatchApiV2CommentCommentidRequest
  property_count: 5
  slug: bugsmash-io-patch-api-v2-comment-commentid-request
- name: PatchApiV2CommentCommentidResponse
  property_count: 17
  slug: bugsmash-io-patch-api-v2-comment-commentid-response
- name: PatchApiV2FolderFolderidRequest
  property_count: 4
  slug: bugsmash-io-patch-api-v2-folder-folderid-request
- name: PatchApiV2FolderFolderidResponse
  property_count: 15
  slug: bugsmash-io-patch-api-v2-folder-folderid-response
- name: PatchApiV2ProjectProjectidRequest
  property_count: 4
  slug: bugsmash-io-patch-api-v2-project-projectid-request
- name: PatchApiV2ProjectProjectidResponse
  property_count: 9
  slug: bugsmash-io-patch-api-v2-project-projectid-response
- name: PatchApiV2WebhookWebhookidRequest
  property_count: 2
  slug: bugsmash-io-patch-api-v2-webhook-webhookid-request
- name: PatchApiV2WebhookWebhookidResponse
  property_count: 10
  slug: bugsmash-io-patch-api-v2-webhook-webhookid-response
- name: PostApiV2FolderResponse
  property_count: 3
  slug: bugsmash-io-post-api-v2-folder-response
- name: PostApiV2ReplyResponse
  property_count: 3
  slug: bugsmash-io-post-api-v2-reply-response
- name: PostApiV2VersionResponse
  property_count: 3
  slug: bugsmash-io-post-api-v2-version-response
- name: PostApiV2WebhookRequest
  property_count: 2
  slug: bugsmash-io-post-api-v2-webhook-request
- name: PostApiV2WebhookResponse
  property_count: 6
  slug: bugsmash-io-post-api-v2-webhook-response
- name: PostApiV2WebhookTestResponse
  property_count: 3
  slug: bugsmash-io-post-api-v2-webhook-test-response
jsonld:
- class_count: 32
  name: Bugsmash Io Context
  property_count: 95
  slug: bugsmash-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.bugsmash.io over streamable HTTP requiring OAuth; 27 tools listed.
  name: BugSmash MCP Server
  slug: bugsmash-mcp-server
modified: '2026-12-24'
name: BugSmash
nav: Providers
network: true
overview: 'BugSmash is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including comments API, folders API, projects API, and 3 more. Tagged areas include Company, Visual Feedback, Design Review, Annotation, and Collaboration.


  The BugSmash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BugSmash''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, signup flow, and 31 more developer resources.'
plans:
- name: BugSmash Plans Pricing
  plan_count: 5
  slug: bugsmash-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: BugSmash Rate Limits
  slug: bugsmash-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: BugSmash API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: bugsmash-io-rules
scopes:
- name: BugSmash Scopes
  scope_count: 13
  slug: bugsmash-io-scopes
  summary_line: 13 scopes
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.0
    developer_ergonomics: 36.6
    discoverability: 80.0
    operational_transparency: 21.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BugSmash Authentication
  slug: bugsmash-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BugSmash Domain Security
  slug: bugsmash-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: bugsmash-io-create-review-project
  slug: bugsmash-io-create-review-project
  url: https://artifacts.apis.io/bugsmash-io/skills/bugsmash-io-create-review-project.md
- name: bugsmash-io-manage-webhooks
  slug: bugsmash-io-manage-webhooks
  url: https://artifacts.apis.io/bugsmash-io/skills/bugsmash-io-manage-webhooks.md
- name: bugsmash-io-triage-review-feedback
  slug: bugsmash-io-triage-review-feedback
  url: https://artifacts.apis.io/bugsmash-io/skills/bugsmash-io-triage-review-feedback.md
slug: bugsmash-io
tags:
- Company
- Visual Feedback
- Design Review
- Annotation
- Collaboration
- Bug Tracking
- Webhook
- MCP
- Proofing
website: https://bugsmash.io/
---
