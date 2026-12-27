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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Contracko Agentic Access
  operation_count: 14
  slug: contracko-com-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server for Contract Management and Contract Parsing tools (import, review, compare and track contracts; parser credits, preflight, upload, job start and results), authenticated with '
  name: Contracko MCP Server
  slug: contracko-mcp-server
- baseURL: https://app.contracko.com/api/v1
  baseurl_source: declared
  description: 'Verify and inspect Contracko integration API keys. Send your API key in `x-contracko-api-key` or `Authorization: Bearer <key>`. Use `GET /health` to confirm the key is valid and discover the granted s'
  name: Contracko Authentication API
  slug: contracko-com-authentication-api
- baseURL: https://app.contracko.com/api/v1
  baseurl_source: declared
  description: Discover and manage contract types that can be referenced when ingesting contracts or queueing parser jobs with an explicit `categoryId`. **Authentication:** API key with `contract:read` for read endp
  name: Contracko Contract Types API
  slug: contracko-com-contract-types-api
- baseURL: https://app.contracko.com/api/v1
  baseurl_source: declared
  description: 'Contracko Parser: separate bulk document processing using Parser credits, not needed to add contracts to your contract register. Without an eligible Parser subscription, the workspace gets a one-time '
  name: Contracko Parsing API
  slug: contracko-com-parsing-api-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/contracko-com/capabilities/contracko-com-capability-edges.yml
  title: Contracko Business Capability Map
  type: CapabilityMap
  url: capabilities/contracko-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contracko-com/agentic-access/contracko-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contracko-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/contracko-com/rate-limits/contracko-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contracko-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contracko-com/plans/contracko-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contracko-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/rules/contracko-com-rules.yml
  title: ''
  type: Spectral
  url: rules/contracko-com-rules.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/json-ld/contracko-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contracko-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/contracko-com/vocabulary/contracko-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contracko-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/contracko-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/data-model/contracko-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contracko-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/contracko-com/changelog/contracko-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contracko-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/conventions/contracko-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/contracko-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/conventions/contracko-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contracko-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/contracko-com/scopes/contracko-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contracko-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/contracko-com/lifecycle/contracko-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/contracko-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/lifecycle/contracko-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contracko-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/errors/contracko-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contracko-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contracko-com/conformance/contracko-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contracko-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/contracko-com/overlays/contracko-com-parsing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contracko-com-parsing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/contracko-com/llms/contracko-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contracko-com-llms.txt
- group: build
  href: https://artifacts.apis.io/contracko-com/mcp/contracko-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/contracko-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/contracko-com/mcp/contracko-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contracko-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contracko-com/well-known/contracko-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contracko-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/contracko-com/hosts/contracko-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contracko-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/contracko-com/integrations/contracko-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/contracko-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contracko-com/vendors/contracko-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contracko-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/contracko-com/packages/contracko-com-packages.yml
  title: ''
  type: SDKs
  url: packages/contracko-com-packages.yml
- group: build
  href: https://artifacts.apis.io/contracko-com/packages/contracko-com-packages.yml
  title: ''
  type: Packages
  url: packages/contracko-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contracko
- group: auth
  href: https://artifacts.apis.io/contracko-com/authentication/contracko-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contracko-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contracko-com/security/contracko-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contracko-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contracko.com/
- group: docs
  title: ''
  type: Documentation
  url: https://contracko.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://contracko.com/developers/api/parsing/reference
- group: company
  title: ''
  type: Blog
  url: https://contracko.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://contracko.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://contracko.com/contact
- group: company
  title: ''
  type: About
  url: https://contracko.com/about
- group: auth
  title: ''
  type: Security
  url: https://contracko.com/features/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contracko.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contracko.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.contracko.com/register?appLanguage=en
- group: start
  title: ''
  type: Login
  url: https://app.contracko.com/login?appLanguage=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contracko
- group: other
  title: ''
  type: X
  url: https://x.com/contracko
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@contracko
- group: commercial
  href: https://artifacts.apis.io/contracko-com/terms/contracko-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contracko-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contracko-com/privacy/contracko-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contracko-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contracko-com/eligibility/contracko-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contracko-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contracko-com/ai-preferences/contracko-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contracko-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contracko/contracko-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://contracko.com/.well-known/skills/index.json
created: '2026-11-04'
description: Contracko (operated by Velocity Ventures B.V., trading as Contracko) is an AI-first contract management platform that reviews every contract for risks and obligations, extracts key contract data, and tracks deadlines, renewals and expirations. It offers a contract repository, AI contract analysis, the Clara legal AI assistant, e-signature, calendar integrations and reporting, plus a Contract Parsing API for uploading contract files and retrieving structured JSON, a contract management API, and an MCP server for LLM agent access.
image: https://contracko.com/og.png
jsonld:
- class_count: 1
  name: Contracko Com Context
  property_count: 3
  slug: contracko-com-context
layout: provider
mcp_servers:
- description: Official Contracko MCP server for Contract Management (clm_*) and Contracko Parser (parser_*) tools. Hosted Streamable HTTP endpoint with OAuth browser sign-in or a dedicated MCP API key sent as Autho
  name: Contracko MCP Server
  slug: contracko-mcp-server
modified: '2026-11-04'
name: Contracko
nav: Providers
network: true
overview: 'Contracko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Contract Types API, Parsing API, and 1 more. Tagged areas include Company, Contract Management, Legal Tech, Artificial Intelligence, and Document Parsing.


  The Contracko catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contracko''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, support, and 44 more developer resources.'
plans:
- name: Contracko Plans Pricing
  plan_count: 4
  slug: contracko-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Contracko Rate Limits
  slug: contracko-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Contracko API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: contracko-com-rules
scopes:
- name: Contracko Scopes
  scope_count: 3
  slug: contracko-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.45
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 63.6
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Contracko Authentication
  slug: contracko-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Contracko Domain Security
  slug: contracko-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: ai-contract-review
  slug: contracko-com-ai-contract-review
  url: https://artifacts.apis.io/contracko-com/skills/contracko-com-ai-contract-review.md
- name: manage-extraction-schemas
  slug: contracko-com-manage-extraction-schemas
  url: https://artifacts.apis.io/contracko-com/skills/contracko-com-manage-extraction-schemas.md
- name: parse-contracts-in-bulk
  slug: contracko-com-parse-contracts-in-bulk
  url: https://artifacts.apis.io/contracko-com/skills/contracko-com-parse-contracts-in-bulk.md
slug: contracko-com
tags:
- Company
- Contract Management
- Legal Tech
- Artificial Intelligence
- Document Parsing
- Data Extraction
- E-Signature
- MCP
website: https://contracko.com/
---
