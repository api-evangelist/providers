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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: na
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.echothread.io/api/public/v1
  baseurl_source: declared
  description: REST API over HTTPS for reading the sites, threads, comments and comment stats an account owns, and for moderating comments (approve, reject, mark spam, reply, delete) and finding or creating threads.
  name: EchoThread Public API
  slug: echothread-public-api
- description: Signed HTTPS webhooks that POST comment, thread and newsletter-subscriber events (comment.created, comment.approved, comment.rejected, comment.deleted, thread.created, subscriber.created, subscriber.d
  name: EchoThread Webhooks
  slug: echothread-webhooks
- description: Open-source (MIT) local stdio Model Context Protocol server, @echothread/mcp, listed in the MCP Registry as io.echothread/mcp. It calls the public API with a personal API token so assistants such as C
  name: EchoThread MCP Server
  slug: echothread-mcp-server
artifact_total: 21
asyncapis:
- description: ''
  name: Echothread Io Webhooks
  slug: echothread-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/echothread-io/plans/echothread-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echothread-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/rules/echothread-io-rules.yml
  title: ''
  type: Spectral
  url: rules/echothread-io-rules.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/json-ld/echothread-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/echothread-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/echothread-io/vocabulary/echothread-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/echothread-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/echothread-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/asyncapi/echothread-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/echothread-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/data-model/echothread-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/echothread-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/components/echothread-io-components.yml
  title: ''
  type: Components
  url: components/echothread-io-components.yml
- group: operate
  href: https://artifacts.apis.io/echothread-io/changelog/echothread-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/echothread-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/conventions/echothread-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/echothread-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://echothread.io/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/echothread-io/authentication/echothread-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echothread-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/echothread-io/scopes/echothread-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/echothread-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://echothread.io/status/
- group: design
  href: https://artifacts.apis.io/echothread-io/lifecycle/echothread-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/echothread-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/errors/echothread-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/echothread-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/echothread-io/conformance/echothread-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echothread-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/echothread-io/overlays/echothread-io-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/echothread-io-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/echothread-io/llms/echothread-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echothread-io-llms.txt
- group: build
  href: https://artifacts.apis.io/echothread-io/mcp/echothread-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/echothread-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/echothread-io/mcp/echothread-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/echothread-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/echothread-io/well-known/echothread-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echothread-io-security.txt
- group: agent
  href: https://artifacts.apis.io/echothread-io/well-known/echothread-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echothread-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/echothread-io/hosts/echothread-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/echothread-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/echothread-io/integrations/echothread-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/echothread-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/echothread-io/vendors/echothread-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/echothread-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/echothread-io/packages/echothread-io-packages.yml
  title: ''
  type: SDKs
  url: packages/echothread-io-packages.yml
- group: build
  href: https://artifacts.apis.io/echothread-io/packages/echothread-io-packages.yml
  title: ''
  type: Packages
  url: packages/echothread-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://echothread.io/docs
- group: auth
  href: https://artifacts.apis.io/echothread-io/security/echothread-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echothread-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echothread-io/security/echothread-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echothread-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://echothread.io/
- group: docs
  title: ''
  type: Documentation
  url: https://echothread.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://echothread.io/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://echothread.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://echothread.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://echothread.io/blog/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://echothread.io/changelog/
- group: operate
  title: ''
  type: Roadmap
  url: https://echothread.io/roadmap/
- group: start
  title: ''
  type: SignUp
  url: https://echothread.io/register
- group: start
  title: ''
  type: Login
  url: https://echothread.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://echothread.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://echothread.io/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ryabinski-labs
- group: company
  title: ''
  type: About
  url: https://echothread.io/about/
- group: operate
  title: ''
  type: Support
  url: mailto:hi@echothread.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://echothread.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://echothread.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://echothread.io/privacy/
created: '2026-12-24'
description: EchoThread is an ad-free, privacy-first embeddable comment system for websites, operated by VectraSEO LLC and built by Yoni Ryabinski. Site owners embed the comment widget with a two-line snippet and get threading, reactions, ML spam screening (via Siftfy), moderation queues, reader sign-in and shared-secret SSO. Developers can read and moderate sites, threads and comments through a token-authenticated public REST API, subscribe to signed webhooks for comment, thread and subscriber events, and manage comments from AI assistants with the open-source @echothread/mcp stdio MCP server or the n8n community node.
image: https://echothread.io/logo-180.png
json_schemas:
- name: GetCommentsCommentidResponse
  property_count: 14
  slug: echothread-io-get-comments-commentid-response
- name: GetSitesSiteidThreadsResponse
  property_count: 15
  slug: echothread-io-get-sites-siteid-threads-response
- name: GetThreadsThreadidCommentsResponse
  property_count: 16
  slug: echothread-io-get-threads-threadid-comments-response
- name: PostCommentsCommentidApproveResponse
  property_count: 14
  slug: echothread-io-post-comments-commentid-approve-response
- name: PostCommentsCommentidRejectResponse
  property_count: 14
  slug: echothread-io-post-comments-commentid-reject-response
- name: PostCommentsCommentidReplyResponse
  property_count: 14
  slug: echothread-io-post-comments-commentid-reply-response
jsonld:
- class_count: 25
  name: Echothread Io Context
  property_count: 40
  slug: echothread-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 11 tools listed.
  name: EchoThread MCP Server
  slug: io-echothread-mcp
modified: '2026-12-25'
name: EchoThread
nav: Providers
network: true
overview: 'EchoThread is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 2 more. Tagged areas include Company, Comments, Comment System, Moderation, and Spam Filtering.


  The EchoThread catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EchoThread''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 42 more developer resources.'
plans:
- name: EchoThread Plans Pricing
  plan_count: 5
  slug: echothread-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: EchoThread Rate Limits
  slug: echothread-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: EchoThread API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: echothread-io-rules
scopes:
- name: EchoThread Scopes
  scope_count: 4
  slug: echothread-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 15.1
      score: 52.4
      weight: 0.15
    base: 52.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.59
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 54.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EchoThread Authentication
  slug: echothread-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EchoThread Domain Security
  slug: echothread-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EchoThread Vulnerability Disclosure
  slug: echothread-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: moderate-pending-comments
  slug: echothread-io-moderate-pending-comments
  url: https://artifacts.apis.io/echothread-io/skills/echothread-io-moderate-pending-comments.md
- name: read-new-comments
  slug: echothread-io-read-new-comments
  url: https://artifacts.apis.io/echothread-io/skills/echothread-io-read-new-comments.md
slug: echothread-io
tags:
- Company
- Comments
- Comment System
- Moderation
- Spam Filtering
- Webhook
- MCP
- Publishing
website: https://echothread.io/
---
