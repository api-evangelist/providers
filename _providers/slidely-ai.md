---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.slidely.ai
  baseurl_source: declared
  description: Beta REST API for generating PowerPoint presentations. A create request submits an initial prompt plus optional attachments (PDF, XLSX, DOCX, images, text), a .pptx design reference or a Slidely templ
  name: Slidely AI API
  slug: slidely-ai-api
- description: Remote Model Context Protocol server that gives ChatGPT and compatible MCP clients tools to create a deck or import an .pptx, list and inspect presentations and slides, choose or build a design system
  name: Slidely MCP Server
  slug: slidely-mcp-server
artifact_total: 17
common:
- group: commercial
  href: https://artifacts.apis.io/slidely-ai/plans/slidely-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slidely-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slidely-ai/rules/slidely-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/slidely-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/slidely-ai/json-ld/slidely-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slidely-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/slidely-ai/vocabulary/slidely-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slidely-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slidely-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slidely-ai/data-model/slidely-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slidely-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slidely-ai/changelog/slidely-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slidely-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/slidely-ai/conventions/slidely-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slidely-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.slidely.ai/
- group: auth
  href: https://artifacts.apis.io/slidely-ai/authentication/slidely-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slidely-ai-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slidely.ai
- group: design
  href: https://artifacts.apis.io/slidely-ai/lifecycle/slidely-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slidely-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slidely-ai/errors/slidely-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slidely-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slidely-ai/conformance/slidely-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slidely-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/slidely-ai/overlays/slidely-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slidely-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/slidely-ai/llms/slidely-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidely-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/slidely-ai/mcp/slidely-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/slidely-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/slidely-ai/mcp/slidely-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slidely-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slidely-ai/well-known/slidely-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slidely-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/slidely-ai/hosts/slidely-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slidely-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/slidely-ai/integrations/slidely-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/slidely-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/slidely-ai/vendors/slidely-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slidely-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slidely-ai/security/slidely-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/slidely-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/slidely-ai/security/slidely-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidely-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidely.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://slidely.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://slidely.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://slidely.ai/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://slidely.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://slidely.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://slidely.ai/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://slidely.ai/roadmap
- group: operate
  title: ''
  type: Support
  url: https://learn.slidely.ai
- group: start
  title: ''
  type: Login
  url: https://slidely.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slidely.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slidely.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slidelyai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/slidelyAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@slidelyai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.prighter.com/portal/slidely-ai
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.slidely.ai/subprocessors
created: '2026-12-23'
description: Slidely AI (Y Combinator) is an AI copilot for professional PowerPoint presentations, available as a web app and as a native Microsoft PowerPoint add-in. It generates and edits on-brand slides in native .pptx format using a company's own templates, master layouts, fonts and colors, with formatting automation, AI infographics, Excel linking and a reusable slide library. Developers can reach it through a beta REST API (asynchronous presentation creation from a prompt and attachments, polling, download and a credit ledger, keyed with x-api-key) and through a remote OAuth-protected Model Context Protocol server that lets ChatGPT and other MCP clients create, review and download decks.
image: https://slidely.ai/social/slidely-default.png
json_schemas:
- name: GetV0CreditsBalanceResponse
  property_count: 1
  slug: slidely-ai-get-v0-credits-balance-response
- name: GetV0CreditsTransactionsResponse
  property_count: 1
  slug: slidely-ai-get-v0-credits-transactions-response
- name: GetV0GetpresentationResponse
  property_count: 4
  slug: slidely-ai-get-v0-getpresentation-response
- name: GetV0GetpresentationcreationstatusResponse
  property_count: 7
  slug: slidely-ai-get-v0-getpresentationcreationstatus-response
- name: PostV0CreatepresentationRequest
  property_count: 4
  slug: slidely-ai-post-v0-createpresentation-request
- name: PostV0CreatepresentationResponse
  property_count: 1
  slug: slidely-ai-post-v0-createpresentation-response
jsonld:
- class_count: 6
  name: Slidely Ai Context
  property_count: 17
  slug: slidely-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at prod.slidely.ai over streamable HTTP requiring OAuth; 13 tools listed.
  name: Slidely MCP Server
  slug: slidely-mcp-server
modified: '2026-12-23'
name: Slidely AI
nav: Providers
network: true
overview: 'Slidely AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Presentations, PowerPoint, and Productivity.


  The Slidely AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slidely AI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 34 more developer resources.'
plans:
- name: Slidely AI Plans Pricing
  plan_count: 15
  slug: slidely-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Slidely AI Rate Limits
  slug: slidely-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Slidely AI API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: slidely-ai-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 17.9
      score: 31.7
      weight: 0.15
    base: 47.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.96
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Slidely AI Authentication
  slug: slidely-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Slidely AI Domain Security
  slug: slidely-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Slidely AI Trust Center
  slug: slidely-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: slidely-ai-create-presentation
  slug: slidely-ai-create-presentation
  url: https://artifacts.apis.io/slidely-ai/skills/slidely-ai-create-presentation.md
slug: slidely-ai
tags:
- Company
- Artificial Intelligence
- Presentations
- PowerPoint
- Productivity
- Generative AI
- MCP
- Enterprise
website: https://slidely.ai/
---
