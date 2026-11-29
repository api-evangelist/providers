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
    agent_card: conformant
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Space Frontiers Agentic Access
  operation_count: 24
  slug: machinelibrary-ai-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- description: 'Hosted Streamable-HTTP MCP server at https://mcp.machinelibrary.ai (legacy https://mcp.spacefrontiers.org still served) exposing nine machinelibrary_* tools: four read-only, idempotent retrieval tools'
  name: Machine Library MCP Server
  slug: machine-library-mcp-server
- description: 'A2A (protocolVersion 0.3.0) research and commerce agent at https://machinelibrary.ai/a2a over JSON-RPC: grounded research answers with citation artifacts, search-access guidance, and prepaid-credit sa'
  name: Machine Library A2A Agent
  slug: machine-library-a2a-agent
- description: 'Self-hosted, MIT-licensed Rust search engine published by Space Frontiers (github.com/SpaceFrontiers/hermes) with a published protobuf wire contract: hermes.SearchService (Search, GetDocument, GetInde'
  name: Hermes Search Engine gRPC API
  slug: hermes-search-engine-grpc-api
- baseURL: https://api.machinelibrary.ai
  baseurl_source: declared
  description: Fetch documents by ID or canonical URI.
  name: Space Frontiers Documents API
  slug: machinelibrary-ai-documents-api
- baseURL: https://api.machinelibrary.ai
  baseurl_source: declared
  description: The Payments API from Space Frontiers — 1 operation(s) for payments.
  name: Space Frontiers Payments API
  slug: machinelibrary-ai-payments-api
- baseURL: https://api.machinelibrary.ai
  baseurl_source: declared
  description: Authenticated, feature-gated streaming of PDF, EPUB, and DJVU library originals.
  name: Space Frontiers Raw document downloads API
  slug: machinelibrary-ai-raw-document-downloads-api
- baseURL: https://api.machinelibrary.ai
  baseurl_source: declared
  description: 'Document recognition: PDF, EPUB, and DJVU to structured Markdown with quality reports.'
  name: Space Frontiers Recognition API
  slug: machinelibrary-ai-recognition-api
- baseURL: https://api.machinelibrary.ai
  baseurl_source: declared
  description: Ranked retrieval and document similarity.
  name: Space Frontiers Search API
  slug: machinelibrary-ai-search-api
- baseURL: https://mcp.machinelibrary.ai
  baseurl_source: declared
  description: Retrieval-augmented conversation workflows.
  name: Space Frontiers Conversations API
  slug: machinelibrary-ai-conversations-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/capabilities/machinelibrary-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/machinelibrary-ai-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://machinelibrary.ai/api/search/rss
- group: agent
  href: https://artifacts.apis.io/machinelibrary-ai/agentic-access/machinelibrary-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/machinelibrary-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/rules/machinelibrary-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/machinelibrary-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/json-ld/machinelibrary-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/machinelibrary-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/vocabulary/machinelibrary-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/machinelibrary-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/machinelibrary-ai/security/machinelibrary-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/machinelibrary-ai-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/hosts/machinelibrary-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/machinelibrary-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/vendors/machinelibrary-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/machinelibrary-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://machinelibrary.ai/status
- group: other
  title: ''
  type: Operations
  url: https://machinelibrary.ai/docs/api/operations
- group: operate
  title: ''
  type: ChangeLog
  url: https://machinelibrary.ai/changelog
- group: other
  title: ''
  type: Datasets
  url: https://machinelibrary.ai/datasets
- group: auth
  title: ''
  type: SecurityTxt
  url: https://machinelibrary.ai/.well-known/security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://machinelibrary.ai/.well-known/api-catalog
- group: docs
  title: ''
  type: OpenAPI
  url: https://machinelibrary.ai/docs/openapi.json
- group: auth
  href: https://artifacts.apis.io/machinelibrary-ai/security/machinelibrary-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/machinelibrary-ai-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/overlays/machinelibrary-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/machinelibrary-ai-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://machinelibrary.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://machinelibrary.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://machinelibrary.ai/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://machinelibrary.ai/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://machinelibrary.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://machinelibrary.ai/contacts
- group: company
  title: ''
  type: Newsroom
  url: https://machinelibrary.ai/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpaceFrontiers
- group: start
  title: ''
  type: SignUp
  url: https://machinelibrary.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://machinelibrary.ai/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machinelibrary.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machinelibrary.ai/privacy
- group: agent
  href: https://artifacts.apis.io/machinelibrary-ai/llms/machinelibrary-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machinelibrary-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/machinelibrary-ai/mcp/machinelibrary-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/machinelibrary-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/machinelibrary-ai/mcp/machinelibrary-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/machinelibrary-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/a2a/machinelibrary-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/machinelibrary-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/machinelibrary-ai/well-known/machinelibrary-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/machinelibrary-ai-well-known.yml
- group: build
  href: https://artifacts.apis.io/machinelibrary-ai/packages/machinelibrary-ai-packages.yml
  title: ''
  type: Packages
  url: packages/machinelibrary-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/machinelibrary-ai/packages/machinelibrary-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/machinelibrary-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/conformance/machinelibrary-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/machinelibrary-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/machinelibrary-ai/authentication/machinelibrary-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/machinelibrary-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/machinelibrary-ai/scopes/machinelibrary-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/machinelibrary-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/conventions/machinelibrary-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/machinelibrary-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/conventions/machinelibrary-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/machinelibrary-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/errors/machinelibrary-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/machinelibrary-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/lifecycle/machinelibrary-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/machinelibrary-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/machinelibrary-ai/security/machinelibrary-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machinelibrary-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/machinelibrary-ai/plans/machinelibrary-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/machinelibrary-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/machinelibrary-ai/rate-limits/machinelibrary-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/machinelibrary-ai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/machinelibrary-ai/changelog/machinelibrary-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/machinelibrary-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/machinelibrary-ai/data-model/machinelibrary-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/machinelibrary-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/machinelibrary-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/regulatory/machinelibrary-ai-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/machinelibrary-ai-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/grpc/machinelibrary-ai-hermes.proto
  title: ''
  type: Protobuf
  url: grpc/machinelibrary-ai-hermes.proto
- group: commercial
  href: https://artifacts.apis.io/machinelibrary-ai/terms/machinelibrary-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/machinelibrary-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/privacy/machinelibrary-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/machinelibrary-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/machinelibrary-ai/eligibility/machinelibrary-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/machinelibrary-ai-eligibility.yml
created: '2026-09-19'
description: 'Space Frontiers is a Wyoming corporation whose search and AI product, Machine Library (formerly Space Frontiers search, moved to machinelibrary.ai on 2026-09-12), is a full-text retrieval API and hosted MCP server over a corpus the provider describes as multi-billion documents: peer-reviewed papers (CrossRef, PubMed, arXiv), books, USPTO patents, Wikipedia, technical standards, YouTube transcripts, and live Reddit, Telegram and Discord posts. It is built for AI agents doing literature review, fact-checking, citation walking and grounded research synthesis, returning compact reranked hits with canonical source URIs (DOI, arXiv, PMID, ISBN) and token-bounded full text. Three surfaces share one account and API key: a REST API at api.machinelibrary.ai (OpenAPI 3.1, pay-as-you-go), a Streamable-HTTP MCP server at mcp.machinelibrary.ai (OAuth 2.1 with PKCE and RFC 7591 dynamic registration against the issuer api.machinelibrary.ai, scope search, or a Bearer API key), and an A2A agent
  at machinelibrary.ai/a2a. It also ships a PDF/EPUB/DJVU-to-Markdown recognition API and Stripe-settled prepaid credit packages for agents (ACP checkout, MPP top-up). The company also publishes Hermes, an open-source Rust search engine with a gRPC contract and Python/TypeScript clients.'
finops:
- has_sources: true
  method: derived
  name: Space Frontiers Finops
  primary_unit: ''
  service_category: ''
  slug: machinelibrary-ai-finops
  template: true
image: https://machinelibrary.ai/press/icon-512.png
json_schemas:
- name: AgentCommentSubmission
  property_count: 9
  slug: machinelibrary-ai-agent-comment-submission
- name: ByUriResponse
  property_count: 0
  slug: machinelibrary-ai-by-uri-response
- name: ConversationRequest
  property_count: 11
  slug: machinelibrary-ai-conversation-request
- name: ConversationResponse
  property_count: 10
  slug: machinelibrary-ai-conversation-response
- name: FeedbackAccepted
  property_count: 2
  slug: machinelibrary-ai-feedback-accepted
- name: RecognitionJobStatus
  property_count: 11
  slug: machinelibrary-ai-recognition-job-status
- name: RecognitionSubmission
  property_count: 3
  slug: machinelibrary-ai-recognition-submission
- name: SearchFeedback
  property_count: 6
  slug: machinelibrary-ai-search-feedback
- name: SearchRequestV2
  property_count: 36
  slug: machinelibrary-ai-search-request-v2
- name: SimilarRequestV2
  property_count: 4
  slug: machinelibrary-ai-similar-request-v2
- name: V2DocumentResponse
  property_count: 3
  slug: machinelibrary-ai-v2-document-response
- name: V2SearchResponse
  property_count: 10
  slug: machinelibrary-ai-v2-search-response
jsonld:
- class_count: 59
  name: Machinelibrary Ai Context
  property_count: 202
  slug: machinelibrary-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.machinelibrary.ai over streamable HTTP requiring OAuth; 9 tools listed.
  name: Space Frontiers MCP Server
  slug: org-spacefrontiers-search
modified: '2026-10-06'
name: Space Frontiers
nav: Providers
network: true
overview: 'Space Frontiers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Documents API, Payments API, Raw document downloads API, and 6 more. Tagged areas include Research, Scholarly Search, Full-Text Search, Retrieval, and RAG.


  The Space Frontiers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Space Frontiers'' developer surface includes changelog, documentation, API reference, getting-started guide, pricing, support, signup flow, and 48 more developer resources.'
plans:
- name: Space Frontiers Plans Pricing
  plan_count: 2
  slug: machinelibrary-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Space Frontiers Rate Limits
  slug: machinelibrary-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Space Frontiers API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 5
  slug: machinelibrary-ai-rules
scopes:
- name: Space Frontiers Scopes
  scope_count: 1
  slug: machinelibrary-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 18.4
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.2
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 81.5
    developer_ergonomics: 59.5
    discoverability: 78.3
    operational_transparency: 50.0
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/machinelibrary-ai/machinelibrary-ai-2026-10-11T110631.png
security:
- kind: authentication
  name: Space Frontiers Authentication
  slug: machinelibrary-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Space Frontiers Domain Security
  slug: machinelibrary-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Space Frontiers Vulnerability Disclosure
  slug: machinelibrary-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: machinelibrary-ai-agent-top-up
  slug: machinelibrary-ai-agent-top-up
- name: machinelibrary-ai-auth
  slug: machinelibrary-ai-auth
- name: machinelibrary-ai-conversation-turn
  slug: machinelibrary-ai-conversation-turn
- name: machinelibrary-ai-grounded-research
  slug: machinelibrary-ai-grounded-research
- name: machinelibrary-ai-install
  slug: machinelibrary-ai-install
- name: machinelibrary-ai-recognize-document
  slug: machinelibrary-ai-recognize-document
slug: machinelibrary-ai
tags:
- Research
- Scholarly Search
- Full-Text Search
- Retrieval
- RAG
- Patents
- Documents
- OCR
- Document Recognition
- MCP
- A2A
- Agent-Native
- AI Agents
- Data
- Search
website: https://machinelibrary.ai/
---
