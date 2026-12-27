---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Pressmark Agentic Access
  operation_count: 9
  slug: pressmark-dev-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Auth API from Pressmark, for auth.
  name: Pressmark Auth API
  slug: pressmark-dev-auth-api
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Copilot API from Pressmark, for copilot.
  name: Pressmark Copilot API
  slug: pressmark-dev-copilot-api
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Feedback API from Pressmark, for feedback.
  name: Pressmark Feedback API
  slug: pressmark-dev-feedback-api
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Generate API from Pressmark, for generate.
  name: Pressmark Generate API
  slug: pressmark-dev-generate-api
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Lifecycle API from Pressmark, for lifecycle.
  name: Pressmark Lifecycle API
  slug: pressmark-dev-lifecycle-api
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Preview API from Pressmark, for preview.
  name: Pressmark Preview API
  slug: pressmark-dev-preview-api
- baseURL: https://pressmark.dev
  baseurl_source: declared
  description: The Pricing API from Pressmark, for pricing.
  name: Pressmark Pricing API
  slug: pressmark-dev-pricing-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/pressmark-dev/agentic-access/pressmark-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pressmark-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pressmark-dev/plans/pressmark-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pressmark-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/rules/pressmark-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pressmark-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/json-ld/pressmark-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pressmark-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pressmark-dev/vocabulary/pressmark-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pressmark-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pressmark-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/data-model/pressmark-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pressmark-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pressmark-dev/changelog/pressmark-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pressmark-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/conventions/pressmark-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pressmark-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/conventions/pressmark-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pressmark-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://pressmark.dev/privacy
- group: operate
  href: https://artifacts.apis.io/pressmark-dev/lifecycle/pressmark-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pressmark-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/lifecycle/pressmark-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pressmark-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/errors/pressmark-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pressmark-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pressmark-dev/conformance/pressmark-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pressmark-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/pressmark-dev/overlays/pressmark-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pressmark-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pressmark-dev/llms/pressmark-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pressmark-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pressmark-dev/a2a/pressmark-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pressmark-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/pressmark-dev/mcp/pressmark-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pressmark-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pressmark-dev/mcp/pressmark-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pressmark-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pressmark-dev/well-known/pressmark-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pressmark-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/pressmark-dev/well-known/pressmark-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pressmark-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/pressmark-dev/hosts/pressmark-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pressmark-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/pressmark-dev/integrations/pressmark-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pressmark-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pressmark-dev/vendors/pressmark-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pressmark-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/pressmark-dev/packages/pressmark-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/pressmark-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/pressmark-dev/packages/pressmark-dev-packages.yml
  title: ''
  type: Packages
  url: packages/pressmark-dev-packages.yml
- group: start
  title: ''
  type: Login
  url: https://pressmark.dev/api/v1/auth/chatgpt/login
- group: auth
  href: https://artifacts.apis.io/pressmark-dev/scopes/pressmark-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pressmark-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pressmark-dev/authentication/pressmark-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pressmark-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pressmark-dev/security/pressmark-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pressmark-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pressmark-dev/security/pressmark-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pressmark-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pressmark.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pressmark.dev/docs
- group: docs
  title: ''
  type: Guides
  url: https://pressmark.dev/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://pressmark.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://pressmark.dev/feedback
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pressmark.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pressmark.dev/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/mooshee/pressmark
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mooshworks/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCTyt2ydOqCp0IyqEM3DtmIg
created: '2026-12-24'
description: Pressmark is a vector document engine and browser-based studio from Moosh Works for creating invoices, estimates, receipts, contracts, leases and real estate agreements as vector PDFs. Users pick a document archetype and design, preview it live and export it, while developers and AI agents can generate PDFs, PNG previews, totals and billing conversions through a REST API described in OpenAPI 3.1 or through a Streamable HTTP Model Context Protocol server at pressmark.dev/mcp.
image: https://pressmark.dev/assets/icon-512.png
json_schemas:
- name: DocumentRequest
  property_count: 58
  slug: pressmark-dev-document-request
- name: GenerateResponse
  property_count: 6
  slug: pressmark-dev-generate-response
- name: LifecycleConvertRequest
  property_count: 7
  slug: pressmark-dev-lifecycle-convert-request
- name: LifecyclePayRequest
  property_count: 5
  slug: pressmark-dev-lifecycle-pay-request
- name: PreviewResponse
  property_count: 3
  slug: pressmark-dev-preview-response
jsonld:
- class_count: 5
  name: Pressmark Dev Context
  property_count: 71
  slug: pressmark-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at pressmark.dev; 7 tools listed.
  name: Pressmark MCP Server
  slug: pressmark-mcp-server
modified: '2026-12-24'
name: Pressmark
nav: Providers
network: true
overview: 'Pressmark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Copilot API, Feedback API, and 4 more. Tagged areas include Company, PDF Generation, Documents, Invoicing, and Contracts.


  The Pressmark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pressmark''s developer surface includes changelog, authentication, documentation, pricing, support, YouTube channel, and 36 more developer resources.'
plans:
- name: Pressmark Plans Pricing
  plan_count: 6
  slug: pressmark-dev-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Pressmark Rate Limits
  slug: pressmark-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Pressmark API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: pressmark-dev-rules
scopes:
- name: Pressmark Scopes
  scope_count: 4
  slug: pressmark-dev-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.52
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pressmark Authentication
  slug: pressmark-dev-authentication
  summary_line: http/oauth2/none · 2 schemes
- kind: domain-security
  name: Pressmark Domain Security
  slug: pressmark-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Pressmark Vulnerability Disclosure
  slug: pressmark-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: pressmark-create-document
  slug: pressmark-dev-create-document
  url: https://artifacts.apis.io/pressmark-dev/skills/pressmark-dev-create-document.md
- name: pressmark-estimate-to-paid
  slug: pressmark-dev-estimate-to-paid
  url: https://artifacts.apis.io/pressmark-dev/skills/pressmark-dev-estimate-to-paid.md
- name: pressmark
  slug: pressmark-dev-pressmark
  url: https://artifacts.apis.io/pressmark-dev/skills/pressmark-dev-pressmark.md
- name: pressmark-report-feedback
  slug: pressmark-dev-report-feedback
  url: https://artifacts.apis.io/pressmark-dev/skills/pressmark-dev-report-feedback.md
slug: pressmark-dev
tags:
- Company
- PDF Generation
- Documents
- Invoicing
- Contracts
- Real Estate
- MCP
- AI Agents
website: https://pressmark.dev/
---
