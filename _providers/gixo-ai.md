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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Gixo Agentic Access
  operation_count: 77
  slug: gixo-ai-agentic-access
  summary_line: 77 operations · 25 acting
api_count: 2
apis:
- description: 'Remote, stateless Streamable HTTP MCP servers for Claude, ChatGPT and other MCP clients: the main connector at gixo.ai/mcp (analysers usable without an account, plus Arc, Lex, Quill, Prism and Busines'
  name: Gixo MCP Server
  slug: gixo-mcp-server
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Account API from Gixo, for account.
  name: Gixo Account API
  slug: gixo-ai-account-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Arc API from Gixo, for arc.
  name: Gixo Arc API
  slug: gixo-ai-arc-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Business API from Gixo, for business.
  name: Gixo Business API
  slug: gixo-ai-business-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Folio API from Gixo, for folio.
  name: Gixo Folio API
  slug: gixo-ai-folio-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The KeystoneApi API from Gixo, for keystoneapi.
  name: Gixo Keystone API
  slug: gixo-ai-keystoneapi-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Lex API from Gixo, for lex.
  name: Gixo Lex API
  slug: gixo-ai-lex-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Lumen API from Gixo, for lumen.
  name: Gixo Lumen API
  slug: gixo-ai-lumen-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The PlatformCatalog API from Gixo, for platformcatalog.
  name: Gixo Platform Catalog API
  slug: gixo-ai-platformcatalog-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The PlatformCommerce API from Gixo, for platformcommerce.
  name: Gixo Platform Commerce API
  slug: gixo-ai-platformcommerce-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The PlatformCredentials API from Gixo, for platformcredentials.
  name: Gixo Platform Credentials API
  slug: gixo-ai-platformcredentials-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The PlatformEvaluation API from Gixo, for platformevaluation.
  name: Gixo Platform Evaluation API
  slug: gixo-ai-platformevaluation-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The PlatformNative API from Gixo, for platformnative.
  name: Gixo Platform Native API
  slug: gixo-ai-platformnative-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The PlatformSandbox API from Gixo, for platformsandbox.
  name: Gixo Platform Sandbox API
  slug: gixo-ai-platformsandbox-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Prism API from Gixo, for prism.
  name: Gixo Prism API
  slug: gixo-ai-prism-api
- baseURL: https://gixo.ai
  baseurl_source: declared
  description: The Quill API from Gixo, for quill.
  name: Gixo Quill API
  slug: gixo-ai-quill-api
artifact_total: 44
asyncapis:
- description: ''
  name: Gixo Ai Webhooks
  slug: gixo-ai-webhooks
collections:
- collection_type: postman
  name: 'Gixo for Platforms — six products: integration simulation'
  slug: postman-gixo-ai-platform
common:
- group: design
  href: https://artifacts.apis.io/gixo-ai/asyncapi/gixo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gixo-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/gixo-ai/agentic-access/gixo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gixo-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gixo-ai/rate-limits/gixo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gixo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gixo-ai/plans/gixo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gixo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/rules/gixo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gixo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/json-ld/gixo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gixo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gixo-ai/vocabulary/gixo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gixo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gixo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/data-model/gixo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gixo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/conventions/gixo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gixo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/conventions/gixo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gixo-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/gixo-ai/sandbox/gixo-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gixo-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gixo-ai/scopes/gixo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gixo-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/lifecycle/gixo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gixo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/errors/gixo-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gixo-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/errors/gixo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gixo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gixo-ai/conformance/gixo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gixo-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/gixo-ai/mcp/gixo-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gixo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gixo-ai/mcp/gixo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gixo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gixo-ai/well-known/gixo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gixo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gixo-ai/hosts/gixo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gixo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/gixo-ai/integrations/gixo-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gixo-ai-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://gixo.ai/security
- group: auth
  href: https://artifacts.apis.io/gixo-ai/authentication/gixo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gixo-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gixo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://gixo.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://gixo.ai/docs/api
- group: docs
  title: ''
  type: Reference
  url: https://gixo.ai/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gixo.ai/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://gixo.ai/platform/integration-guide.html
- group: commercial
  title: ''
  type: Pricing
  url: https://gixo.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://gixo.ai/support
- group: start
  title: ''
  type: Login
  url: https://gixo.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://gixo.ai/register?returnUrl=%2Fplatform%23trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gixo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gixo.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gixo-ai
- group: build
  title: ''
  type: Postman
  url: https://gixo.ai/platform/gixo-platform.postman_collection.json
- group: company
  title: ''
  type: About
  url: https://gixo.ai/about
- group: auth
  href: https://artifacts.apis.io/gixo-ai/security/gixo-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gixo-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gixo-ai/security/gixo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gixo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gixo-ai/security/gixo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gixo-ai-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://gixo.ai/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://gixo.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gixo.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://gixo.ai/security
created: '2026-12-24'
description: 'Gixo is an AI document platform operated by Zencraft Consultancy Private Limited that turns source material into finished business work: Lumen presentations, Quill articles, Prism charts and infographics, Arc proposals and RFP responses, Lex contract drafting and review, Folio books and Keystone project delivery. It publishes an Enterprise REST API (gixo_live_ keys), a pay-per-run Gixo for Platforms API with a free deterministic simulator, a Keystone projects API, and remote OAuth-protected MCP servers for Claude, ChatGPT and other MCP clients.'
image: https://gixo.ai/images/og/gixo-og-20260530.png
json_schemas:
- name: ApiArtifact
  property_count: 21
  slug: gixo-ai-api-artifact
- name: CreateArcProposalRequest
  property_count: 6
  slug: gixo-ai-create-arc-proposal-request
- name: CreateLexDocumentRequest
  property_count: 17
  slug: gixo-ai-create-lex-document-request
- name: CreateLumenPresentationRequest
  property_count: 9
  slug: gixo-ai-create-lumen-presentation-request
- name: CreatePlatformCredential
  property_count: 5
  slug: gixo-ai-create-platform-credential
- name: CreatePrismVisualRequest
  property_count: 6
  slug: gixo-ai-create-prism-visual-request
- name: CreateQuillArticleRequest
  property_count: 22
  slug: gixo-ai-create-quill-article-request
- name: PlatformNativeBalance
  property_count: 6
  slug: gixo-ai-platform-native-balance
- name: PlatformNativeQuote
  property_count: 12
  slug: gixo-ai-platform-native-quote
- name: ProjectDeliverableLinkCommand
  property_count: 9
  slug: gixo-ai-project-deliverable-link-command
- name: ProjectMilestoneCommercialCommand
  property_count: 13
  slug: gixo-ai-project-milestone-commercial-command
- name: ProjectTimeSave
  property_count: 6
  slug: gixo-ai-project-time-save
jsonld:
- class_count: 120
  name: Gixo Ai Context
  property_count: 505
  slug: gixo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at gixo.ai requiring OAuth.
  name: Gixo MCP Server
  slug: gixo-mcp-server
modified: '2026-12-24'
name: Gixo
nav: Providers
network: true
overview: 'Gixo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Arc API, Business API, and 13 more. Tagged areas include Company, Artificial Intelligence, Presentations, Proposals, and Content Generation.


  The Gixo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gixo''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, support, and 39 more developer resources.'
plans:
- name: Gixo Plans Pricing
  plan_count: 18
  slug: gixo-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Gixo Rate Limits
  slug: gixo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Gixo API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 3
  slug: gixo-ai-rules
scopes:
- name: Gixo Scopes
  scope_count: 18
  slug: gixo-ai-scopes
  summary_line: 18 scopes
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.23
      facet: regulatory
      mean: 15.1
      score: 56.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.59
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 66.9
    discoverability: 68.3
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gixo Authentication
  slug: gixo-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Gixo Domain Security
  slug: gixo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gixo Vulnerability Disclosure
  slug: gixo-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gixo Trust Center
  slug: gixo-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: gixo-draft-proposal
  slug: gixo-ai-draft-proposal
  url: https://artifacts.apis.io/gixo-ai/skills/gixo-ai-draft-proposal.md
- name: gixo-generate-presentation
  slug: gixo-ai-generate-presentation
  url: https://artifacts.apis.io/gixo-ai/skills/gixo-ai-generate-presentation.md
- name: gixo-platform-paid-run
  slug: gixo-ai-platform-run
  url: https://artifacts.apis.io/gixo-ai/skills/gixo-ai-platform-run.md
slug: gixo-ai
tags:
- Company
- Artificial Intelligence
- Presentations
- Proposals
- Content Generation
- Legal
- Charts
- MCP
- Project Management
- Documents
website: https://gixo.ai/
---
